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

def create_component_and_page():
    # Get component name from user with validation
    component_name = get_valid_component_name("Enter the component name: ")
    
    # Convert component name to proper cases
    component_dir_name = component_name  # Keep the original input as folder name
    component_file_name = format_component_name(component_name) + ".jsx"
    
    # Define paths
    components_base_path = "src/app/components"
    pages_base_path = "src/app"  # Pages inside src/app
    
    component_dir_path = os.path.join(components_base_path, component_dir_name)
    component_file_path = os.path.join(component_dir_path, component_file_name)
    
    # Check if component already exists
    if os.path.exists(component_file_path):
        overwrite = input(f"⚠️  Component '{component_file_name}' already exists. Overwrite? (y/n): ").strip().lower()
        if overwrite not in ['y', 'yes']:
            print("Operation cancelled.")
            return
    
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
    except Exception as e:
        print(f"❌ Error creating component file: {e}")
        return
    
    # Ask if user wants to create a page
    create_page = input("Do you want to create a page for this component? (y/n): ").strip().lower()
    
    if create_page in ['y', 'yes']:
        page_dir_path = os.path.join(pages_base_path, component_dir_name)
        page_file_path = os.path.join(page_dir_path, "page.jsx")
        
        # Check if page already exists
        if os.path.exists(page_file_path):
            overwrite_page = input(f"⚠️  Page at '{page_dir_path}' already exists. Overwrite? (y/n): ").strip().lower()
            if overwrite_page not in ['y', 'yes']:
                print(f"\n🎉 Successfully created component '{component_file_name.replace('.jsx', '')}' (page creation skipped)!")
                return
        
        # Create page directory
        try:
            os.makedirs(page_dir_path, exist_ok=True)
            print(f"✓ Created page directory: {page_dir_path}")
        except Exception as e:
            print(f"❌ Error creating page directory: {e}")
            return
        
        # Create page file with basic template
        page_template = f"""import {component_file_name.replace('.jsx', '')} from '../components/{component_dir_name}/{component_file_name}';

const {component_file_name.replace('.jsx', '')}Page = () => {{
  return (
    <div>
      <{component_file_name.replace('.jsx', '')} />
    </div>
  );
}};

export default {component_file_name.replace('.jsx', '')}Page;
"""
        
        try:
            with open(page_file_path, 'w') as f:
                f.write(page_template)
            print(f"✓ Created page file: {page_file_path}")
        except Exception as e:
            print(f"❌ Error creating page file: {e}")
            return
        
        print(f"\n🎉 Successfully created component '{component_file_name.replace('.jsx', '')}' and corresponding page!")
    else:
        print(f"\n🎉 Successfully created component '{component_file_name.replace('.jsx', '')}'!")

def main():
    print("🚀 Next.js Component & Page Generator")
    print("=" * 50)
    print("📝 **Naming Guidelines:**")
    print("   • No spaces allowed")
    print("   • Use camelCase, kebab-case, or snake_case")
    print("   • Only letters, numbers, hyphens, underscores")
    print("   • Cannot start with numbers")
    print("=" * 50)
    
    while True:
        create_component_and_page()
        
        continue_creating = input("\nDo you want to create another component? (y/n): ").strip().lower()
        if continue_creating not in ['y', 'yes']:
            print("👋 Goodbye!")
            break

if __name__ == "__main__":
    main()