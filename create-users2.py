#!/usr/bin/python3

# INET4031
# Your Name
# Date Created
# Date Last Modified

# Import necessary modules:
# os - to run system commands
# re - for regular expressions
# sys - to read input from stdin (the input file)
# dry_run variable: True if user chose dry-run mode (Y)
# In dry-run mode, commands are printed but not executed.
# In normal mode, commands are executed with os.system()
# Error messages and skipped line messages are only shown in dry-run mode.


import os
import re
import sys

def main():
    # Ask the user if they want to do a dry-run or actually create users
    dry_run_input = input("Run in dry-run mode? (Y/N): ").strip().upper()
    dry_run = True if dry_run_input == 'Y' else False

    for line in sys.stdin:
        # Check if the line is commented out (starts with #)
        match = re.match("^#", line)

        # Split the input line into fields separated by ':'
        fields = line.strip().split(':')

        # Skip this line if it is a comment or does not have exactly 5 fields
        if match or len(fields) != 5:
            if dry_run:
                print("[DRY-RUN] Skipping invalid or commented line:", line.strip())
            continue

        # Extract username, password, and full name (GECOS field for passwd file)
        username = fields[0]
        password = fields[1]
        gecos = "%s %s,,," % (fields[3], fields[2])

        # Split the groups field into a list of groups (comma-separated)
        groups = fields[4].split(',')

        # Inform user which account is being created
        print("==> Creating account for %s..." % (username))
        cmd = "/usr/sbin/adduser --disabled-password --gecos '%s' %s" % (gecos, username)
        if dry_run:
            print("[DRY-RUN] Would execute:", cmd)
        else:
            os.system(cmd)

        # Inform user that password is being set
        print("==> Setting the password for %s..." % (username))
        cmd = "/bin/echo -ne '%s\n%s' | /usr/bin/sudo /usr/bin/passwd %s" % (password, password, username)
        if dry_run:
            print("[DRY-RUN] Would execute:", cmd)
        else:
            os.system(cmd)

        # Assign user to groups if any are specified
        for group in groups:
            if group != '-':
                print("==> Assigning %s to the %s group..." % (username, group))
                cmd = "/usr/sbin/adduser %s %s" % (username, group)
                if dry_run:
                    print("[DRY-RUN] Would execute:", cmd)
                else:
                    os.system(cmd)

if __name__ == '__main__':
    main()
