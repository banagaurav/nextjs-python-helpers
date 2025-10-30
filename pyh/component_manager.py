import os
import re

def validate_component_name(name):
    """Validate component name and provide helpful feedback"""
    if not name:
        return False, "❌ Component name cannot be empty!"
    
    # Check for spaces
    if ' ' in name:
        return False, "❌ Spaces are not allowed in component names!\n   💡 Use camelCase, kebab-case, or snake_case instead.\n   📝 Examples: 'userProfile', 'user-profile', 'user_profile'"
    
    # Check for special characters (only allow letters, numbers, -, _)
    if not re.match(r'^[a-zA-Z0-9_-]+$', name):
        return False, "❌ Only letters, numbers, hyphens (-), and underscores (_) are allowed!"
    
    # Check if starts with number
    if name[0].isdigit():
        return False, "❌ Component name cannot start with a number!"
    
    return True, "✓ Valid component name"

def format_component_name(name):
    """Format component name to proper file name"""
    component_file_name = name
    
    # Convert to PascalCase based on separators
    if '_' in component_file_name:
        component_file_name = ''.join(word.capitalize() for word in component_file_name.split('_'))
    elif '-' in component_file_name:
        component_file_name = ''.join(word.capitalize() for word in component_file_name.split('-'))
    else:
        # For camelCase input, capitalize first letter
        component_file_name = component_file_name[0].upper() + component_file_name[1:]
    
    return component_file_name

def show_naming_examples():
    """Show examples of good naming conventions"""
    print("\n💡 **Naming Convention Examples:**")
    print("   camelCase:    'userProfile', 'imageGallery', 'navBar'")
    print("   kebab-case:   'user-profile', 'image-gallery', 'nav-bar'")
    print("   snake_case:   'user_profile', 'image_gallery', 'nav_bar'")
    print("   📝 All will be converted to: 'UserProfile', 'ImageGallery', 'NavBar'")

def get_valid_component_name(prompt):
    """Get a valid component name from user with validation"""
    while True:
        name = input(prompt).strip()
        is_valid, message = validate_component_name(name)
        
        if is_valid:
            return name
        else:
            print(message)
            show_naming_examples()
            print("Please try again.\n")

def add_component_to_existing_dir():
    # Define paths
    components_base_path = "src/app/components"
    
    # Check if components directory exists
    if not os.path.exists(components_base_path):
        print("❌ Components directory not found!")
        print(f"Expected path: {components_base_path}")
        return
    
    # Get all existing component directories
    try:
        existing_dirs = [d for d in os.listdir(components_base_path) 
                        if os.path.isdir(os.path.join(components_base_path, d))]
    except Exception as e:
        print(f"❌ Error reading components directory: {e}")
        return
    
    if not existing_dirs:
        print("❌ No existing component directories found!")
        return
    
    print("\n📁 Existing Component Directories:")
    print("-" * 40)
    for i, dir_name in enumerate(existing_dirs, 1):
        print(f"{i}. {dir_name}")
    
    # Let user choose directory first
    while True:
        try:
            choice = input(f"\nSelect a directory (1-{len(existing_dirs)}) or type the name: ").strip()
            
            if choice.isdigit():
                choice_num = int(choice)
                if 1 <= choice_num <= len(existing_dirs):
                    selected_dir = existing_dirs[choice_num - 1]
                    break
                else:
                    print(f"❌ Please enter a number between 1 and {len(existing_dirs)}")
            else:
                # User typed a directory name
                if choice in existing_dirs:
                    selected_dir = choice
                    break
                else:
                    print("❌ Directory not found. Please choose from the list or type an existing directory name.")
                    print("Available directories:", ", ".join(existing_dirs))
        except ValueError:
            print("❌ Please enter a valid number or directory name")
    
    print(f"✓ Selected directory: {selected_dir}")
    
    # Get new component name with validation
    component_name = get_valid_component_name("\nEnter the name for the new component: ")
    
    # Format component name
    component_file_name = format_component_name(component_name) + ".jsx"
    
    # Check if component already exists in the directory
    component_path = os.path.join(components_base_path, selected_dir, component_file_name)
    
    if os.path.exists(component_path):
        overwrite = input(f"⚠️  Component '{component_file_name}' already exists. Overwrite? (y/n): ").strip().lower()
        if overwrite not in ['y', 'yes']:
            print("Operation cancelled.")
            return
    
    # Create component file with basic template
    component_template = f"""import React from 'react';

const {component_file_name.replace('.jsx', '')} = () => {{
  return (
    <div>
      <h1>{component_file_name.replace('.jsx', '')} Component</h1>
      <p>This component is located in {selected_dir} directory</p>
    </div>
  );
}};

export default {component_file_name.replace('.jsx', '')};
"""
    
    try:
        with open(component_path, 'w') as f:
            f.write(component_template)
        print(f"✓ Created component: {component_path}")
        print(f"🎉 Successfully added '{component_file_name.replace('.jsx', '')}' to '{selected_dir}' directory!")
    except Exception as e:
        print(f"❌ Error creating component: {e}")

def create_new_component_in_new_dir():
    # Get component name with validation
    component_name = get_valid_component_name("Enter the component name: ")
    
    # Convert component name to proper cases
    component_dir_name = component_name  # Keep the original input as folder name
    component_file_name = format_component_name(component_name) + ".jsx"
    
    # Define paths
    components_base_path = "src/app/components"
    
    component_dir_path = os.path.join(components_base_path, component_dir_name)
    component_file_path = os.path.join(component_dir_path, component_file_name)
    
    # Check if directory already exists
    if os.path.exists(component_dir_path):
        print(f"⚠️  Directory '{component_dir_name}' already exists.")
        choice = input("Do you want to add the component to this existing directory? (y/n): ").strip().lower()
        if choice in ['y', 'yes']:
            # Check if component file already exists
            if os.path.exists(component_file_path):
                overwrite = input(f"⚠️  Component '{component_file_name}' already exists. Overwrite? (y/n): ").strip().lower()
                if overwrite not in ['y', 'yes']:
                    print("Operation cancelled.")
                    return
        else:
            print("Operation cancelled.")
            return
    else:
        # Create component directory
        try:
            os.makedirs(component_dir_path, exist_ok=True)
            print(f"✓ Created component directory: {component_dir_path}")
        except Exception as e:
            print(f"❌ Error creating component directory: {e}")
            return
    
    # Create component file with basic template
    component_template = f"""import React from 'react';

const {component_file_name.replace('.jsx', '')} = () => {{
  return (
    <div>
      <h1>{component_file_name.replace('.jsx', '')} Component</h1>
    </div>
  );
}};

export default {component_file_name.replace('.jsx', '')};
"""
    
    try:
        with open(component_file_path, 'w') as f:
            f.write(component_template)
        print(f"✓ Created component file: {component_file_path}")
        print(f"🎉 Successfully created new component '{component_file_name.replace('.jsx', '')}'!")
    except Exception as e:
        print(f"❌ Error creating component file: {e}")

def main():
    print("🚀 Next.js Component Manager")
    print("=" * 50)
    print("📝 **Naming Guidelines:**")
    print("   • No spaces allowed")
    print("   • Use camelCase, kebab-case, or snake_case")
    print("   • Only letters, numbers, hyphens, underscores")
    print("   • Cannot start with numbers")
    print("=" * 50)
    
    while True:
        print("\n📋 Available Options:")
        print("1. Add component to existing directory")
        print("2. Create new component in new directory")
        print("3. Exit")
        
        choice = input("\nChoose an option (1-3): ").strip()
        
        if choice == '1':
            add_component_to_existing_dir()
        elif choice == '2':
            create_new_component_in_new_dir()
        elif choice == '3':
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please select 1, 2, or 3.")
        
        if choice in ['1', '2']:
            continue_creating = input("\nDo you want to perform another operation? (y/n): ").strip().lower()
            if continue_creating not in ['y', 'yes']:
                print("👋 Goodbye!")
                break

if __name__ == "__main__":
    main()