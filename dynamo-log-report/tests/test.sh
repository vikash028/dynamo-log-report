#!/bin/bash

# pytest is baked into the environment image (environment/Dockerfile).
pytest /tests/test_outputs.py -rA --json-report --json-report-file=/app/ctrf.json

if [ $? -eq 0 ]; then
  echo 1 > /reward
else
  echo 0 > /reward
fi
