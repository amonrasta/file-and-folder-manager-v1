import os
import pandas as pd
import logging

# Set up logging
logging.basicConfig(
    filename="folder_renaming.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger()


def rename_garmin_folders():
    """Rename folders in the garmin directory to use cleaned_SKU."""
    print("Starting to rename garmin folders...")

    # Load the garmin_products.xlsx file
    try:
        df = pd.read_excel("garmin_products.xlsx")
        print(f"Loaded {len(df)} products from garmin_products.xlsx")

        # Print first few rows for debugging
        print("Sample data from spreadsheet:")
        print(df.head())
        print(f"Columns: {df.columns.tolist()}")
    except Exception as e:
        print(f"Error loading garmin_products.xlsx: {e}")
        return

    # Create a mapping from ID to cleaned_SKU
    id_to_sku = {}
    for _, row in df.iterrows():
        if pd.notna(row["ID"]) and pd.notna(row["clean_SKU"]):
            # Convert to string first
            id_val = str(int(row["ID"]))  # Convert to int first to remove any decimals
            sku_val = str(int(row["clean_SKU"]))  # Convert to int to remove decimals

            # Ensure the SKU doesn't have any decimals
            sku_val = sku_val.replace(".", "")

            id_to_sku[id_val] = sku_val

    # Get all folders in the garmin directory
    garmin_dir = "garmin"
    if not os.path.isdir(garmin_dir):
        print(f"Error: {garmin_dir} directory not found")
        return

    folders = [
        f for f in os.listdir(garmin_dir) if os.path.isdir(os.path.join(garmin_dir, f))
    ]
    print(f"Found {len(folders)} folders in {garmin_dir} directory")

    # Track statistics
    renamed = 0
    errors = 0
    skipped = 0

    # Rename each folder
    for folder in folders:
        source_path = os.path.join(garmin_dir, folder)

        # Check if the folder name is a product ID
        folder_no_decimal = folder.replace(".", "")  # Remove any existing decimals

        if folder_no_decimal in id_to_sku:
            # Get the cleaned SKU
            cleaned_sku = id_to_sku[folder_no_decimal]
            dest_path = os.path.join(garmin_dir, cleaned_sku)

            if os.path.exists(dest_path) and source_path != dest_path:
                print(
                    f"WARNING: Destination {dest_path} already exists. Skipping {folder}."
                )
                logger.warning(
                    f"Destination {dest_path} already exists. Skipping {folder}."
                )
                skipped += 1
                continue

            try:
                # Rename the folder
                if source_path != dest_path:  # Only rename if different
                    os.rename(source_path, dest_path)
                    print(f"Renamed: {folder} -> {cleaned_sku}")
                    logger.info(f"Renamed: {folder} -> {cleaned_sku}")
                    renamed += 1
                else:
                    print(f"Folder {folder} already has correct name. Skipping.")
                    skipped += 1
            except Exception as e:
                print(f"Error renaming {folder}: {e}")
                logger.error(f"Error renaming {folder}: {e}")
                errors += 1
        else:
            print(f"Skipping folder {folder} - No matching product ID found")
            logger.info(f"Skipping folder {folder} - No matching product ID found")
            skipped += 1

    print(f"\nRenaming complete!")
    print(f"Successfully renamed: {renamed}")
    print(f"Errors: {errors}")
    print(f"Skipped: {skipped}")
    print(f"See folder_renaming.log for details")


if __name__ == "__main__":
    rename_garmin_folders()
