#!/bin/bash

# Ensure output directory exists for test results
mkdir -p /logs/verifier

# pytest is baked into the environment image (environment/Dockerfile).
pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA

if [ $? -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
  echo 1 > /app/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
  echo 0 > /app/reward.txt
fi

