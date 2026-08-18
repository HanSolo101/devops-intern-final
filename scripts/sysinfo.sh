#!/usr/bin/env bash
# ==============================================================================
# DevOps Intern Final Assessment - System Info Script
# Script: scripts/sysinfo.sh
# Description: Prints current user, date, and disk usage summary.
# ==============================================================================

set -euo pipefail

echo "=========================================="
echo "          SYSTEM INFORMATION              "
echo "=========================================="

echo ""
echo "[1] Current User:"
whoami

echo ""
echo "[2] Current Date & Time:"
date

echo ""
echo "[3] Disk Usage Summary (df -h):"
df -h

echo ""
echo "=========================================="
echo "          END OF SYSINFO REPORT           "
echo "=========================================="
