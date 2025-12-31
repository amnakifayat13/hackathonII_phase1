#!/usr/bin/env python3
"""
Main entry point for the In-Memory Todo Console Application.

Supports:
- Normal CLI mode (python main.py add ...)
- Interactive console mode (python main.py)

Architecture:
- TaskStateManager (state)
- ValidationEnforcer (validation)
- ConsoleInteractionHandler (CLI logic)
"""

import argparse
import signal
import sys
import shlex

from services.task_state_manager import TaskStateManager
from core.validation.enforcer import ValidationEnforcer
from cli.console_handler import ConsoleInteractionHandler


# -------------------------------
# Argument Parser
# -------------------------------
def create_parser():
    parser = argparse.ArgumentParser(
        description="In-Memory Todo Console Application",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py add --title "Buy groceries" --description "Milk, bread, eggs"
  python main.py list
  python main.py complete --id <task_id>
  python main.py update --id <task_id> --title "New title" --description "New Items"
  python main.py delete --id <task_id>

Interactive mode:
  python main.py
        """
    )

    subparsers = parser.add_subparsers(dest="command")

    # Add
    add_parser = subparsers.add_parser("add", help="Add a new todo task")
    add_parser.add_argument("--title", required=True, help="Task title")
    add_parser.add_argument("--description", default="", help="Task description")

    # List
    subparsers.add_parser("list", help="List all todo tasks")

    # Complete
    complete_parser = subparsers.add_parser("complete", help="Mark task as completed")
    complete_parser.add_argument("--id", required=True, help="Task ID")

    # Update ✅
    update_parser = subparsers.add_parser("update", help="Update a task")
    update_parser.add_argument("--id", required=True, help="Task ID")
    update_parser.add_argument("--title", help="New title")
    update_parser.add_argument("--description", help="New description")

    # Delete
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("--id", required=True, help="Task ID")

    return parser


# -------------------------------
# Signal Handler
# -------------------------------
def signal_handler(sig, frame):
    print("\nShutting down gracefully...")
    sys.exit(0)


# -------------------------------
# Command Executor
# -------------------------------
def execute_command(args, console_handler):
    if args.command == "add":
        print(console_handler.handle_add_command(args.title, args.description))

    elif args.command == "list":
        print(console_handler.handle_list_command())

    elif args.command == "complete":
        print(console_handler.handle_complete_command(args.id))

    elif args.command == "update":
        print(
            console_handler.handle_update_command(
                task_id=args.id,
                title=args.title,
                description=args.description
            )
        )

    elif args.command == "delete":
        print(console_handler.handle_delete_command(args.id))


# -------------------------------
# Interactive Mode
# -------------------------------
def interactive_mode(parser, console_handler):
    print("In-Memory Todo Console (interactive mode)")
    print("Type 'help' to see commands, 'exit' to quit.\n")

    while True:
        try:
            raw_input_line = input("> ").strip()

            if not raw_input_line:
                continue

            if raw_input_line.lower() in ("exit", "quit"):
                print("Goodbye 👋")
                break

            if raw_input_line.lower() == "help":
                parser.print_help()
                continue

            # ✅ Proper shell-style parsing
            args = parser.parse_args(shlex.split(raw_input_line))
            execute_command(args, console_handler)

        except SystemExit:
            continue
        except KeyboardInterrupt:
            print("\nGoodbye 👋")
            break
        except Exception as e:
            print(f"Error: {e}")


# -------------------------------
# Main Entry
# -------------------------------
def main():
    signal.signal(signal.SIGINT, signal_handler)

    parser = create_parser()

    # Initialize agents ONCE (shared memory)
    task_state_manager = TaskStateManager()
    validation_enforcer = ValidationEnforcer()
    console_handler = ConsoleInteractionHandler(
        task_state_manager,
        validation_enforcer
    )

    # CLI mode
    if len(sys.argv) > 1:
        args = parser.parse_args()
        execute_command(args, console_handler)
    else:
        interactive_mode(parser, console_handler)


if __name__ == "__main__":
    main()
