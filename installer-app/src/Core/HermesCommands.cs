using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Threading;
using System.Threading.Tasks;

namespace HermesKurulum.Core
{
    /// <summary>Running the installed Hermes: version check and opening chat/dashboard/desktop with the
    /// freshly written user settings (new User env vars are not yet in this process' environment).</summary>
    public static class HermesCommands
    {
        static readonly string[] UserVars = { "HERMES_HOME", "SSL_CERT_FILE", "REQUESTS_CA_BUNDLE", "CURL_CA_BUNDLE", "NODE_EXTRA_CA_CERTS", "PYTHONUTF8", "PYTHONIOENCODING" };

        public static Dictionary<string, string> FreshEnv(HermesPaths paths, IEnvironmentStore env)
        {
            var d = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
            foreach (var v in UserVars)
            {
                var val = env.GetUser(v);
                if (!string.IsNullOrEmpty(val)) d[v] = val;
            }
            d["HERMES_HOME"] = paths.HermesHome;
            d["PYTHONUTF8"] = "1";
            d["PYTHONIOENCODING"] = "utf-8";
            d["PYTHONPATH"] = null; d["PYTHONHOME"] = null;
            var bin = Path.GetDirectoryName(paths.HermesExe);
            var path = Environment.GetEnvironmentVariable("PATH") ?? "";
            d["PATH"] = bin + ";" + string.Join(";", path.Split(';').Where(p => !string.Equals(p.Trim(), bin, StringComparison.OrdinalIgnoreCase)));
            return d;
        }

        public static async Task<string> VersionAsync(HermesPaths paths, IEnvironmentStore env, Action<string> log, CancellationToken ct)
        {
            if (!File.Exists(paths.HermesExe)) return null;
            var r = await ProcessRunner.RunAsync(paths.HermesExe, "--version", FreshEnv(paths, env), null, null, TimeSpan.FromSeconds(300), ct, paths.HermesHome).ConfigureAwait(false);
            var text = (r.StdOut ?? "").Trim();
            if (r.ExitCode != 0 || text.Length == 0) { log?.Invoke("hermes --version başarısız (çıkış " + r.ExitCode + "): " + (r.StdErr ?? "").Trim()); return null; }
            return text.Split('\n').Select(l => l.Trim()).FirstOrDefault(l => l.Length > 0);
        }

        /// <summary>Opens a new console window running `hermes <args>` (chat, dashboard ...).</summary>
        public static void OpenConsole(HermesPaths paths, IEnvironmentStore env, string hermesArgs, string title)
        {
            var psi = new ProcessStartInfo("cmd.exe", "/k title " + title + " && " + ProcessRunner.Quote(paths.HermesExe) + " " + hermesArgs)
            {
                UseShellExecute = false, WorkingDirectory = paths.HermesHome,
            };
            foreach (var kv in FreshEnv(paths, env))
            {
                if (kv.Value == null) psi.EnvironmentVariables.Remove(kv.Key); else psi.EnvironmentVariables[kv.Key] = kv.Value;
            }
            Process.Start(psi);
        }

        public static void OpenDesktop(HermesPaths paths, IEnvironmentStore env)
        {
            var bat = paths.StartDesktopBat;
            var psi = File.Exists(bat)
                ? new ProcessStartInfo("cmd.exe", "/c " + ProcessRunner.Quote(bat)) { UseShellExecute = false, CreateNoWindow = true }
                : new ProcessStartInfo(paths.DesktopExe) { UseShellExecute = false };
            foreach (var kv in FreshEnv(paths, env))
            {
                if (kv.Value == null) psi.EnvironmentVariables.Remove(kv.Key); else psi.EnvironmentVariables[kv.Key] = kv.Value;
            }
            psi.EnvironmentVariables["HERMES_STREAM_READ_TIMEOUT"] = "1800";
            Process.Start(psi);
        }

        /// <summary>True when <paramref name="executablePath"/> is the Hermes install folder or a file inside it.
        /// A sibling folder such as <c>hermes2</c> does not match. <c>\\?\</c> long-path prefixes are ignored.</summary>
        public static bool IsUnderHermesInstall(string executablePath, string homeDir)
        {
            if (string.IsNullOrWhiteSpace(executablePath) || string.IsNullOrWhiteSpace(homeDir)) return false;
            var path = executablePath;
            if (path.StartsWith(@"\\?\", StringComparison.Ordinal)) path = path.Substring(4);
            var root = homeDir.TrimEnd('\\') + "\\";
            return path.StartsWith(root, StringComparison.OrdinalIgnoreCase);
        }

        /// <summary>Hermes processes whose executable lives under %LOCALAPPDATA%\hermes.
        /// Other python.exe or bash.exe processes on the machine are not included.</summary>
        public static List<RunningHermesProcess> ListRunningHermes(HermesPaths paths)
        {
            var list = new List<RunningHermesProcess>();
            foreach (var p in Process.GetProcesses())
            {
                try
                {
                    var f = p.MainModule?.FileName;
                    if (IsUnderHermesInstall(f, paths.HomeDir))
                        list.Add(new RunningHermesProcess(p.ProcessName, p.Id, f));
                }
                catch { }
                finally { p.Dispose(); }
            }
            return list;
        }

        /// <summary>Display strings such as <c>python [15480]</c>, kept for existing callers.</summary>
        public static List<string> RunningHermes(HermesPaths paths)
        {
            return ListRunningHermes(paths).ConvertAll(p => p.ToString());
        }

        /// <summary>
        /// One PowerShell statement that stops only processes whose executable is under <paramref name="installRoot"/>.
        /// The text is a single line so a paste cannot break a backtick continuation. The text box may wrap it visually.
        /// Returns an empty string when there is nothing to stop or the install folder is missing.
        /// </summary>
        public static string BuildStopProcessCommand(IEnumerable<RunningHermesProcess> processes, string installRoot)
        {
            var list = new List<RunningHermesProcess>();
            var seenIds = new HashSet<int>();
            if (processes != null)
            {
                foreach (var p in processes)
                {
                    if (p == null || p.Id <= 0 || string.IsNullOrWhiteSpace(p.ProcessName)) continue;
                    if (!seenIds.Add(p.Id)) continue;
                    list.Add(p);
                }
            }
            if (list.Count == 0 || string.IsNullOrWhiteSpace(installRoot)) return "";

            var root = installRoot.Trim().TrimEnd('\\') + "\\";
            string idList = string.Join(",", list.Select(p => p.Id.ToString()));
            return "$root = " + PsSingleQuote(root) + "; $ids = @(" + idList + "); "
                + "Get-Process -Id $ids -ErrorAction SilentlyContinue | "
                + "Where-Object { try { $_.Path -and $_.Path.StartsWith($root, [StringComparison]::OrdinalIgnoreCase) } catch { $false } } | "
                + "Stop-Process -Force";
        }

        static string PsSingleQuote(string s) => "'" + (s ?? "").Replace("'", "''") + "'";
    }

    /// <summary>A Hermes-related process the installer found under the Hermes home directory.</summary>
    public sealed class RunningHermesProcess
    {
        public string ProcessName { get; }
        public int Id { get; }
        public string Path { get; }

        public RunningHermesProcess(string processName, int id, string path = null)
        {
            ProcessName = processName ?? "";
            Id = id;
            Path = path ?? "";
        }

        public override string ToString() => ProcessName + " [" + Id + "]";
    }
}
