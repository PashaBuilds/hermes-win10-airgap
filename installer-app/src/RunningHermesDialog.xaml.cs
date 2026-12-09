using System;
using System.Collections.Generic;
using System.Linq;
using System.Windows;
using System.Windows.Threading;
using HermesKurulum.Core;

namespace HermesKurulum
{
    public partial class RunningHermesDialog : Window
    {
        readonly DispatcherTimer _copiedTimer = new DispatcherTimer { Interval = TimeSpan.FromSeconds(2) };

        public RunningHermesDialog(IEnumerable<RunningHermesProcess> processes, string installRoot)
        {
            InitializeComponent();
            var list = (processes ?? Enumerable.Empty<RunningHermesProcess>()).Where(p => p != null).ToList();
            ProcessCountText.Text = FormatCount(list);
            ProcessListText.Text = list.Count == 0 ? "(yok)" : string.Join(", ", list);
            string cmd = HermesCommands.BuildStopProcessCommand(list, installRoot);
            CommandBox.Text = cmd;
            CopyButton.IsEnabled = !string.IsNullOrEmpty(cmd);
            _copiedTimer.Tick += (s, e) =>
            {
                _copiedTimer.Stop();
                CopiedText.Visibility = Visibility.Collapsed;
                CopyButton.Content = "Komutu kopyala";
            };
        }

        public string CommandText => CommandBox.Text ?? "";

        static string FormatCount(IList<RunningHermesProcess> list)
        {
            if (list.Count == 0) return "Açık olanlar";
            var groups = list.GroupBy(p => p.ProcessName ?? "", StringComparer.OrdinalIgnoreCase)
                             .Select(g => g.Key + " " + g.Count());
            return list.Count + " süreç: " + string.Join(", ", groups);
        }

        void Copy_Click(object sender, RoutedEventArgs e)
        {
            var cmd = CommandBox.Text;
            if (string.IsNullOrEmpty(cmd)) return;
            try
            {
                Clipboard.SetText(cmd);
                CopiedText.Visibility = Visibility.Visible;
                CopyButton.Content = "Kopyalandı";
                _copiedTimer.Stop();
                _copiedTimer.Start();
            }
            catch (Exception ex)
            {
                MessageBox.Show("Komut panoya kopyalanamadı: " + ex.Message, Title, MessageBoxButton.OK, MessageBoxImage.Warning);
            }
        }

        void Ok_Click(object sender, RoutedEventArgs e)
        {
            DialogResult = true;
            Close();
        }

        void Cancel_Click(object sender, RoutedEventArgs e)
        {
            DialogResult = false;
            Close();
        }
    }
}
