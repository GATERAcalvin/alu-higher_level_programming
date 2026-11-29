#!/bin/bash
# Sends a GET with X-HolbertonSchool-User-Id: 98 and displays the body.
curl -s -H "X-HolbertonSchool-User-Id: 98" "$1"
