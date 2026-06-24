#!/bin/bash
set -e

pytest /tests/test_outputs.py > /logs/verifier/test-stdout.txt 2>&1

echo 1 > /logs/verifier/reward.txt