#!/bin/bash
echo "Cleaning output directory and build artifacts..."
rm -rf /app/output/*
cd /app/src && make clean
echo "Workspace is clean."