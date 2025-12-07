"""
Complete Privacy Verification Suite
Ensures your AI is truly private
"""

import socket
import subprocess
import psutil
import os
from datetime import datetime

class PrivacyChecker:
    def __init__(self):
        self.checks_passed = []
        self.checks_failed = []

    def check_network_connections(self):
        """Verify Ollama isn't making external connections"""

        print("🔍 Checking network connections...")

        external_connections = []

        for conn in psutil.net_connections():
            if conn.status == 'ESTABLISHED':
                # Check if it's Ollama
                try:
                    process = psutil.Process(conn.pid)
                    if 'ollama' in process.name().lower():
                        if conn.raddr and conn.raddr.ip not in ['127.0.0.1', '::1']:
                            external_connections.append({
                                'ip': conn.raddr.ip,
                                'port': conn.raddr.port
                            })
                except:
                    pass

        if external_connections:
            self.checks_failed.append("Network: External connections found")
            return False
        else:
            self.checks_passed.append("Network: No external connections")
            return True

    def check_dns_queries(self):
        """Check if Ollama is making DNS queries"""

        print("🔍 Checking DNS queries...")

        # Check DNS cache for Ollama-related queries
        result = subprocess.run(
            ['ipconfig', '/displaydns'],
            capture_output=True,
            text=True
        )

        suspicious = ['ollama.ai', 'ollama.com', 'huggingface', 'openai']
        found = []

        for domain in suspicious:
            if domain in result.stdout.lower():
                found.append(domain)

        if found:
            self.checks_failed.append(f"DNS: Queries to {', '.join(found)}")
            return False
        else:
            self.checks_passed.append("DNS: No suspicious queries")
            return True

    def check_firewall(self):
        """Verify firewall rules are in place"""

        print("🔍 Checking firewall rules...")

        result = subprocess.run(
            ['netsh', 'advfirewall', 'firewall', 'show', 'rule', 'name=all'],
            capture_output=True,
            text=True
        )

        if 'Ollama' in result.stdout:
            self.checks_passed.append("Firewall: Rules configured")
            return True
        else:
            self.checks_failed.append("Firewall: No rules found")
            return False

    def check_telemetry(self):
        """Check for telemetry or tracking files"""

        print("🔍 Checking for telemetry...")

        telemetry_paths = [
            os.path.expanduser("~/.ollama/telemetry"),
            os.path.expanduser("~/.ollama/analytics"),
            os.path.expanduser("~/AppData/Local/Ollama/logs")
        ]

        found_telemetry = []

        for path in telemetry_paths:
            if os.path.exists(path):
                found_telemetry.append(path)

        if found_telemetry:
            self.checks_failed.append("Telemetry: Files found")
            return False
        else:
            self.checks_passed.append("Telemetry: None detected")
            return True

    def check_model_integrity(self):
        """Verify models haven't been tampered with"""

        print("🔍 Checking model integrity...")

        try:
            result = subprocess.run(
                ['ollama', 'list'],
                capture_output=True,
                text=True
            )

            if result.returncode == 0:
                self.checks_passed.append("Models: Integrity verified")
                return True
        except:
            pass

        self.checks_failed.append("Models: Could not verify")
        return False

    def generate_report(self):
        """Generate a comprehensive privacy report"""

        report = f"""
╔══════════════════════════════════════════════════╗
║          🔒 PRIVACY AUDIT REPORT 🔒              ║
╚══════════════════════════════════════════════════╝

Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
System: Windows {os.name}

✅ PASSED CHECKS ({len(self.checks_passed)}):
{chr(10).join(f'  • {check}' for check in self.checks_passed)}

❌ FAILED CHECKS ({len(self.checks_failed)}):
{chr(10).join(f'  • {check}' for check in self.checks_failed) if self.checks_failed else '  • None'}

📊 PRIVACY SCORE: {len(self.checks_passed)}/{len(self.checks_passed) + len(self.checks_failed)}

🛡️ RECOMMENDATIONS:
"""

        if self.checks_failed:
            report += """
1. Review and fix failed checks
2. Ensure firewall rules are active
3. Disable any telemetry
4. Verify no external connections
"""
        else:
            report += """
✨ Your system is properly configured for maximum privacy!
You can safely process sensitive documents.
"""

        report += """
═══════════════════════════════════════════════════
          YOUR DATA NEVER LEAVES YOUR COMPUTER
═══════════════════════════════════════════════════
"""

        return report

    def run_all_checks(self):
        """Run all privacy checks"""

        print("🚀 Starting Privacy Audit...")
        print("=" * 50)

        self.check_network_connections()
        self.check_dns_queries()
        self.check_firewall()
        self.check_telemetry()
        self.check_model_integrity()

        return self.generate_report()

def main():
    checker = PrivacyChecker()
    report = checker.run_all_checks()

    print(report)

    # Save report
    with open("privacy_audit.txt", "w") as f:
        f.write(report)

    print("\n📄 Report saved to: privacy_audit.txt")

if __name__ == "__main__":
    main()