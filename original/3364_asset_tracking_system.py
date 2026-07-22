import csv
import datetime
import re
import os

print(os.getcwd())

# Stores all asset records during the program session
assets = []

# List of valid room codes that assets can be assigned to
rooms = [
    "R101", "R102", "R103", "R201", "R202", "R203",
    "R301", "R302", "R303", "R401", "R402", "R403",
    "R501", "R502", "R503", "R601", "R602", "R603"
]


# Displays the main menu options to the user
def display_menu():
    print(
        "\nMain Menu",
        "Select from the following options:",
        "1 Create new asset",
        "2 View assets",
        "3 Update asset",
        "4 Delete asset",
        "5 Load assets from file",
        "6 Save or backup assets to file",
        "7 Exit",
        sep="\n"
    )


# Gets and validates the user's menu choice
# Returns a number from 1 to 7
def get_menu_choice():
    while True:
        try:
            choice = int(input("Input a number corresponding to the option you wish to use: "))
            if 1 <= choice <= 7:
                return choice
            else:
                print("Please input a valid number between 1 and 7.")
        except ValueError:
            print("Please input a valid number between 1 and 7.")


# Gets and validates a unique asset tag in the format X0000
def get_valid_asset_tag(assets):
    asset_regex = r"^[A-Z][0-9]{4}$"

    while True:
        asset_tag = input("Input asset tag (1 letter followed by 4 numbers, e.g. A0001): ").strip().upper()

        if not re.match(asset_regex, asset_tag):
            print("Invalid asset tag format. Use 1 letter followed by 4 numbers, e.g. A0001.")
        # Prevent duplicate asset tags from being created
        elif any(asset["Asset Tag"] == asset_tag for asset in assets):
            print("Asset tag already in use.")
        else:
            print("Asset tag accepted.")
            return asset_tag


# Gets and validates a room tag in the format X000
# Also checks that the room exists in the allowed room list
def get_valid_room_tag(rooms):
    room_regex = r"^[A-Z][0-9]{3}$"

    while True:
        room_tag = input("Input room code (1 letter followed by 3 numbers, e.g. R101): ").strip().upper()

        if not re.match(room_regex, room_tag):
            print("Invalid room format. Use 1 letter followed by 3 numbers, e.g. R101.")
        elif room_tag not in rooms:
            print("Room does not exist.")
            print("Valid rooms are:", ", ".join(rooms))
        else:
            print("Room code accepted.")
            return room_tag


# Gets and validates the equipment state from a fixed list of valid states
def get_asset_state():
    while True:
        print(
            "\nAsset State",
            "1 Needs Repair",
            "2 Under Repair",
            "3 In Storage",
            "4 Other",
            sep="\n"
        )

        try:
            asset_state = int(input("Input the number that corresponds to the asset state: "))

            if asset_state == 1:
                return "Needs Repair"
            elif asset_state == 2:
                return "Under Repair"
            elif asset_state == 3:
                return "In Storage"
            elif asset_state == 4:
                return "Other"
            else:
                print("Invalid asset state.")
        except ValueError:
            print("Invalid asset state.")


# Gets and validates whether the equipment is currently in use
def get_in_use():
    while True:
        in_use = input("Is the equipment currently in use? (Y/N): ").strip().upper()

        if in_use == "Y":
            return "Yes"
        elif in_use == "N":
            return "No"
        else:
            print("Invalid input. Enter Y or N.")


# Gets and validates the date last imaged
# Ensures the date is in DD/MM/YYYY format and not in the future
def get_valid_date():
    while True:
        date_imaged = input("Input the date the asset was last imaged in format DD/MM/YYYY: ").strip()

        try:
            date_object = datetime.datetime.strptime(date_imaged, "%d/%m/%Y").date()
            today = datetime.date.today()

            # Future dates are not allowed
            if date_object > today:
                print("Date cannot be in the future.")
            else:
                return date_imaged
        except ValueError:
            print("Invalid date. Please input date in DD/MM/YYYY format.")


# Gets the notes for the asset
# Limits notes to 200 characters
def get_notes():
    max_length = 200

    while True:
        notes = input(f"Input notes (maximum {max_length} characters): ").strip()

        if len(notes) <= max_length:
            return notes
        else:
            print(f"Notes are too long. Please keep them to {max_length} characters or fewer.")


# Searches for an asset by its asset tag
# Returns the asset dictionary if found, otherwise returns None
def find_asset_by_tag(assets, asset_tag):
    for asset in assets:
        if asset["Asset Tag"] == asset_tag:
            return asset
    return None


# Checks whether an asset state is one of the valid allowed values
def is_valid_asset_state(asset_state):
    valid_states = ["Needs Repair", "Under Repair", "In Storage", "Other"]
    return asset_state in valid_states


# Creates a new asset using validated user input
# Returns True if the asset is saved, otherwise returns False
def create_asset(assets, rooms):
    print(
        "\nThe following pieces of information are required to create an asset:",
        "1 Asset Tag (1 letter followed by 4 numbers, e.g. A0001)",
        "2 Room Location (1 letter followed by 3 numbers, e.g. R101)",
        "3 Equipment State",
        "4 In Use (Yes/No)",
        "5 Date Last Imaged (DD/MM/YYYY)",
        "6 Notes",
        sep="\n"
    )

    while True:
        try:
            create = int(input("Do you wish to create an asset? (1 Yes, 0 No): "))
            if create == 0:
                return False
            elif create == 1:
                break
            else:
                print("Invalid input. Please select 1 or 0.")
        except ValueError:
            print("Invalid input. Please select 1 or 0.")

    asset_tag = get_valid_asset_tag(assets)
    room_tag = get_valid_room_tag(rooms)
    asset_state = get_asset_state()
    in_use = get_in_use()
    date_imaged = get_valid_date()
    notes = get_notes()

    new_asset = {
        "Asset Tag": asset_tag,
        "Room Tag": room_tag,
        "Asset State": asset_state,
        "In Use": in_use,
        "Date Last Imaged": date_imaged,
        "Notes": notes
    }

    while True:
        print(f"""
Asset Data:
Asset Tag: {asset_tag}
Room Tag: {room_tag}
Asset State: {asset_state}
In Use: {in_use}
Date Last Imaged: {date_imaged}
Notes: {notes}
""")
        try:
            add_asset = int(input("Do you wish to save asset? (1 Yes, 0 No): "))

            if add_asset == 1:
                assets.append(new_asset)
                print(f"Asset {asset_tag} saved.")
                return True
            elif add_asset == 0:
                print("Asset not saved.")
                return False
            else:
                print("Invalid input. Please select 1 or 0.")
        except ValueError:
            print("Invalid input. Please select 1 or 0.")


# Displays all currently stored assets in a readable format
def view_assets(assets):
    if not assets:
        print("No assets available.")
        return

    print("\nAsset List")
    print("-" * 60)

    for asset in assets:
        print(f"""Asset Tag: {asset['Asset Tag']}
Room Tag: {asset['Room Tag']}
Asset State: {asset['Asset State']}
In Use: {asset['In Use']}
Date Last Imaged: {asset['Date Last Imaged']}
Notes: {asset['Notes']}
{"-" * 60}""")


# Updates one or more fields of an existing asset
# Returns True if at least one update was made, otherwise returns False
def update_asset(assets, rooms):
    if not assets:
        print("No assets available to update.")
        return False

    asset_tag = input("Enter the asset tag of the asset to update: ").strip().upper()
    asset = find_asset_by_tag(assets, asset_tag)

    if asset is None:
        print("Asset not found.")
        return False

    changes_made = False

    while True:
        print(f"""
Current Asset Details:
Asset Tag: {asset['Asset Tag']}
Room Tag: {asset['Room Tag']}
Asset State: {asset['Asset State']}
In Use: {asset['In Use']}
Date Last Imaged: {asset['Date Last Imaged']}
Notes: {asset['Notes']}
""")

        print(
            "Update Asset",
            "1 Update room tag",
            "2 Update asset state",
            "3 Update in use status",
            "4 Update date last imaged",
            "5 Update notes",
            "6 Return to main menu",
            sep="\n"
        )

        try:
            choice = int(input("Select an option: "))

            if choice == 1:
                asset["Room Tag"] = get_valid_room_tag(rooms)
                print("Room tag updated successfully.")
                changes_made = True

            elif choice == 2:
                asset["Asset State"] = get_asset_state()
                print("Asset state updated successfully.")
                changes_made = True

            elif choice == 3:
                asset["In Use"] = get_in_use()
                print("In use status updated successfully.")
                changes_made = True

            elif choice == 4:
                asset["Date Last Imaged"] = get_valid_date()
                print("Date last imaged updated successfully.")
                changes_made = True

            elif choice == 5:
                asset["Notes"] = get_notes()
                print("Notes updated successfully.")
                changes_made = True

            elif choice == 6:
                if changes_made:
                    print("Finished updating asset.")
                else:
                    print("No changes made.")
                return changes_made

            else:
                print("Invalid option. Please select a number from 1 to 6.")
                continue

            while True:
                again = input("Do you want to update another field for this asset? (Y/N): ").strip().upper()
                if again == "Y":
                    break
                elif again == "N":
                    return changes_made
                else:
                    print("Invalid input. Enter Y or N.")

        except ValueError:
            print("Invalid option. Please select a number from 1 to 6.")


# Deletes an existing asset after confirmation
# Returns True if deleted, otherwise returns False
def delete_asset(assets):
    if not assets:
        print("No assets available to delete.")
        return False

    asset_tag = input("Enter the asset tag of the asset to delete: ").strip().upper()
    asset = find_asset_by_tag(assets, asset_tag)

    if asset is None:
        print("Asset not found.")
        return False

    print(f"""
Asset to delete:
Asset Tag: {asset['Asset Tag']}
Room Tag: {asset['Room Tag']}
Asset State: {asset['Asset State']}
In Use: {asset['In Use']}
Date Last Imaged: {asset['Date Last Imaged']}
Notes: {asset['Notes']}
""")

    while True:
        confirm = input("Are you sure you want to delete this asset? (Y/N): ").strip().upper()

        if confirm == "Y":
            assets.remove(asset)
            print(f"Asset {asset_tag} deleted successfully.")
            return True
        elif confirm == "N":
            print("Deletion cancelled.")
            return False
        else:
            print("Invalid input. Enter Y or N.")


# Writes all assets to a CSV file
# Used by both save and backup functions to avoid repeated code
def write_assets_to_csv(file, assets):
    writer = csv.writer(file)
    writer.writerow([
        "Asset Tag",
        "Room Tag",
        "Asset State",
        "In Use",
        "Date Last Imaged",
        "Notes"
    ])

    for asset in assets:
        writer.writerow([
            asset["Asset Tag"],
            asset["Room Tag"],
            asset["Asset State"],
            asset["In Use"],
            asset["Date Last Imaged"],
            asset["Notes"]
        ])


# Saves assets to a CSV file or creates a backup file
# Returns True if the file operation is successful, otherwise returns False
def save_assets_to_file(assets):
    if not assets:
        print("No assets available to save.")
        return False

    print(
        "\nSave or Backup Assets",
        "1 Save assets",
        "2 Backup assets",
        "3 Cancel",
        sep="\n"
    )

    while True:
        try:
            choice = int(input("Select an option: "))

            if choice == 1:
                filename = input("Enter file name to save to (without .csv): ").strip()
                if filename == "":
                    print("File name cannot be empty.")
                    continue

                full_filename = f"{filename}.csv"

                # Save allows overwriting, but only after user confirmation
                if os.path.exists(full_filename):
                    while True:
                        overwrite = input("File already exists. Overwrite? (Y/N): ").strip().upper()
                        if overwrite == "Y":
                            break
                        elif overwrite == "N":
                            print("Save cancelled.")
                            return False
                        else:
                            print("Invalid input. Enter Y or N.")

                try:
                    with open(full_filename, mode="w", newline="") as file:
                        write_assets_to_csv(file, assets)

                    print(f"Assets saved successfully to {full_filename}.")
                    return True

                except OSError:
                    print("File could not be created or written to.")
                    return False

            elif choice == 2:
                filename = input("Enter backup file name (without .csv): ").strip()
                if filename == "":
                    print("File name cannot be empty.")
                    continue

                full_filename = f"{filename}.csv"

                # Backup creates a new file and should not overwrite an existing one
                try:
                    with open(full_filename, mode="x", newline="") as file:
                        write_assets_to_csv(file, assets)

                    print(f"Backup created successfully as {full_filename}.")
                    return True

                except FileExistsError:
                    print("A file with that name already exists. Choose a different backup name.")
                    return False
                except OSError:
                    print("File could not be created or written to.")
                    return False

            elif choice == 3:
                print("Save/backup cancelled.")
                return False

            else:
                print("Invalid option. Please select 1, 2, or 3.")

        except ValueError:
            print("Invalid option. Please select 1, 2, or 3.")


# Loads assets from a CSV file
# Invalid rows and duplicates are skipped instead of crashing the program
# Returns True if at least one asset is loaded, otherwise returns False
def load_assets_from_file(assets, rooms):
    filename = input("Enter file name to load (without .csv): ").strip()

    if filename == "":
        print("File name cannot be empty.")
        return False

    full_filename = f"{filename}.csv"

    loaded_count = 0
    duplicate_count = 0
    invalid_count = 0

    expected_header = [
        "Asset Tag",
        "Room Tag",
        "Asset State",
        "In Use",
        "Date Last Imaged",
        "Notes"
    ]

    try:
        with open(full_filename, mode="r", newline="") as file:
            reader = csv.reader(file)
            rows = list(reader)

            if not rows:
                print("File is empty.")
                return False

            # Only skip first row if it matches the expected header
            if [item.strip() for item in rows[0]] == expected_header:
                rows = rows[1:]

            for row in rows:
                if len(row) != 6:
                    invalid_count += 1
                    continue

                asset_tag = row[0].strip().upper()
                room_tag = row[1].strip().upper()
                asset_state = row[2].strip()
                in_use = row[3].strip().capitalize()
                date_imaged = row[4].strip()
                notes = row[5].strip()

                if not re.match(r"^[A-Z][0-9]{4}$", asset_tag):
                    invalid_count += 1
                    continue

                if any(asset["Asset Tag"] == asset_tag for asset in assets):
                    duplicate_count += 1
                    continue

                if not re.match(r"^[A-Z][0-9]{3}$", room_tag):
                    invalid_count += 1
                    continue

                if room_tag not in rooms:
                    invalid_count += 1
                    continue

                if not is_valid_asset_state(asset_state):
                    invalid_count += 1
                    continue

                if in_use not in ["Yes", "No"]:
                    invalid_count += 1
                    continue

                try:
                    date_object = datetime.datetime.strptime(date_imaged, "%d/%m/%Y").date()
                    if date_object > datetime.date.today():
                        invalid_count += 1
                        continue
                except ValueError:
                    invalid_count += 1
                    continue

                if len(notes) > 200:
                    invalid_count += 1
                    continue

                new_asset = {
                    "Asset Tag": asset_tag,
                    "Room Tag": room_tag,
                    "Asset State": asset_state,
                    "In Use": in_use,
                    "Date Last Imaged": date_imaged,
                    "Notes": notes
                }

                assets.append(new_asset)
                loaded_count += 1

    except FileNotFoundError:
        print("File not found.")
        return False
    except OSError:
        print("File could not be opened.")
        return False

    print("\nLoad Summary")
    print(f"Assets loaded: {loaded_count}")
    print(f"Duplicates skipped: {duplicate_count}")
    print(f"Invalid records skipped: {invalid_count}")

    return loaded_count > 0


# Handles the user's exit decision when unsaved changes exist
# Returns "save", "exit", or "cancel"
def confirm_exit_with_unsaved_changes():
    while True:
        print("\nYou have unsaved changes.")
        print("1 Save before exiting")
        print("2 Exit without saving")
        print("3 Cancel")

        try:
            choice = int(input("Select an option: "))

            if choice == 1:
                return "save"
            elif choice == 2:
                return "exit"
            elif choice == 3:
                return "cancel"
            else:
                print("Invalid option. Please select 1, 2, or 3.")
        except ValueError:
            print("Invalid option. Please select 1, 2, or 3.")


# Main program loop
# Controls the menu system and tracks whether changes have been saved
def main():
    unsaved_changes = False

    while True:
        display_menu()
        choice = get_menu_choice()

        if choice == 1:
            if create_asset(assets, rooms):
                unsaved_changes = True

        elif choice == 2:
            view_assets(assets)

        elif choice == 3:
            if update_asset(assets, rooms):
                unsaved_changes = True

        elif choice == 4:
            if delete_asset(assets):
                unsaved_changes = True

        elif choice == 5:
            if load_assets_from_file(assets, rooms):
                unsaved_changes = True

        elif choice == 6:
            if save_assets_to_file(assets):
                unsaved_changes = False

        elif choice == 7:
            if unsaved_changes:
                exit_choice = confirm_exit_with_unsaved_changes()

                if exit_choice == "save":
                    if save_assets_to_file(assets):
                        print("Exiting program.")
                        break
                elif exit_choice == "exit":
                    print("Exiting program.")
                    break
                elif exit_choice == "cancel":
                    continue
            else:
                print("Exiting program.")
                break


if __name__ == "__main__":
    main()