# from avandra import AdvantragUserAuth

# # Initialize your auth system
# auth = AdvantragUserAuth()

# # Register your own users
# auth.register("babawaleoluwasegun90@yahoo.com", "ezekiel", "Oluwasegun12")

# # Try logging in
# result = auth.login("babawaleoluwasegun90@yahoo.com", "Oluwasegun12")
# print(result)


# interactive_usage.py
# Copy the AdvantragUserAuth class from the main file first, then use this:

from avandra import AdvantragUserAuth  # Import the class

def interactive_demo():
    """Interactive demonstration - you can modify this as needed"""
    
    # Create an instance of the auth system
    auth = AdvantragUserAuth()
    
    print("Welcome to Advantra Authentication System!")
    print("-" * 40)
    
    # Register some users
    print("\n🔥 Registering users...")
    
    # Register first user
    result1 = auth.register("babawaleoluwasegun90@gmail.com", "Admin User", "oluwasegun12")
    print(f"Admin registration: {result1}")
    
    # Register second user  
    result2 = auth.register("emperorshezy@gmail.com", "Student User", "emperor1234")
    print(f"Student registration: {result2}")
    
    # Try invalid registration
    result3 = auth.register("faroqloud@gmail.com", "student user", "short")
    print(f"Invalid registration: {result3}")
    
    print("\n🔐 Testing login...")
    
    # Test successful login
    login_result = auth.login("babawaleoluwasegun90@gmail.com", "oluwasegun12")
    print(f"Admin login: {login_result}")
    
    # Test failed login
    bad_login = auth.login("faroqloud@gmail.com", "short")
    print(f"Failed login: {bad_login}")
    
    print("\n👥 Listing all users...")
    users = auth.list_users()
    print(f"All users: {users}")
    
    """ print("\n🔄 Updating password...")
    update_result = auth.update_password(1, "admin123!", "newadminpass123")
    print(f"Password update: {update_result}")
    
    print("\n🗑️ Removing a user...")
    remove_result = auth.remove_user(2)
    print(f"User removal: {remove_result}")
    
    print("\n📋 Final user list...")
    final_users = auth.list_users()
    print(f"Final users: {final_users}") """

if __name__ == "__main__":
    interactive_demo()