# Module 7 Lab 14 - Background Processing with Threads

## Project Title
Simulated Download Manager

## Description
This program simulates downloading files using a background thread.

## Thread Design
Worker thread downloads files.
Main thread prints updates using queue.

## Responsiveness
Main thread shows "Waiting for updates..." while running.

## Thread-Safety
Queue is used instead of shared variables.

## Error Handling
Handles empty list and runtime errors.

## Reflection
Threading prevents freezing and improves responsiveness.
It introduces risks like synchronization issues.
Queue helped make it safe.