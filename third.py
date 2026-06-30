import os
import shutil

def organize_images():
    print("--- CodeAlpha Automated File Organizer (.jpg) ---")
    
    # Define source directory path and target directory path[cite: 2]
    source_dir = input("Enter the full path of the folder to scan (Source): ").strip()
    target_dir = input("Enter the full path of the destination folder (Target): ").strip()
    
    # Check if the source directory exists
    if not os.path.exists(source_dir):
        print("❌ Error: The source folder path does not exist. Please check and try again.")
        return
        
    # Create the target folder automatically if it doesn't exist yet[cite: 2]
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
        print(f"📁 Created target directory structure at: {target_dir}")
        
    moved_count = 0
    
    # Iterate through all files in the source directory[cite: 2]
    for file_name in os.listdir(source_dir):
        # Target only .jpg extensions[cite: 2]
        if file_name.lower().endswith(".jpg"):
            source_file_path = os.path.join(source_dir, file_name)
            target_file_path = os.path.join(target_dir, file_name)
            
            try:
                # Safely move the file[cite: 2]
                shutil.move(source_file_path, target_file_path)
                print(f"🚀 Successfully moved: {file_name}")
                moved_count += 1
            except Exception as e:
                print(f"❌ Failed to move {file_name}. Error: {e}")
                
    print("\n" + "-"*40)
    print(f"🤖 Automation complete! Total '.jpg' files moved: {moved_count}")
    print("-"*40)

if __name__ == "__main__":
    organize_images()
