using System;
using System.Collections.Generic;
using System.IO;
using System.Windows;
using System.Windows.Threading;
using HermesKurulum.Core;

namespace HermesKurulum
{
    public partial class App : Application
    {
        protected override void OnStartup(StartupEventArgs e)
        {
            DispatcherUnhandledException += (s, a) =>
            {
                try
                {
                    File.WriteAllText(Path.Combine(Environment.CurrentDirectory, "hermes-unhandled.txt"), a.Exception.ToString());
                }
                catch { }
                MessageBox.Show("Beklenmeyen hata: " + a.Exception.Message + "\n\nAyrıntılar kayıt dosyasında.", "Hermes Kurulum Asistanı",
                                MessageBoxButton.OK, MessageBoxImage.Error);
                (MainWindow as MainWindow)?.LogUnhandled(a.Exception);
                a.Handled = true;
            };
            bool preview = e.Args != null && Array.Exists(e.Args, a =>
                string.Equals(a, "--onizle-acik-hermes", StringComparison.OrdinalIgnoreCase));
            base.OnStartup(e);
            if (!preview)
            {
                var window = new MainWindow();
                MainWindow = window;
                window.Show();
                return;
            }
            var root = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), "hermes");
            var sample = new List<RunningHermesProcess>();
            string py = Path.Combine(root, "app", "resources", "agent-payload", "tools", "python", "python.exe");
            string bash = Path.Combine(root, "app", "resources", "agent-payload", "tools", "git", "bin", "bash.exe");
            for (int i = 1; i <= 50; i++) sample.Add(new RunningHermesProcess("python", 30000 + i, py));
            sample.Add(new RunningHermesProcess("bash", 40001, bash));
            sample.Add(new RunningHermesProcess("bash", 40002, bash));
            try
            {
                var dlg = new RunningHermesDialog(sample, root)
                {
                    WindowStartupLocation = WindowStartupLocation.CenterScreen,
                    ShowInTaskbar = true
                };
                dlg.ShowDialog();
            }
            catch (Exception ex)
            {
                MessageBox.Show(ex.ToString(), "Hermes önizleme hatası", MessageBoxButton.OK, MessageBoxImage.Error);
            }
            Shutdown();
        }
    }
}
