import re
from typing import Dict, Any

class AdvantragUserAuth:
    def __init__(self):
        """Initialize the authentication system with empty users dictionary"""
        self.users: Dict[int, Dict[str, Any]] = {}
        self.next_user_id = 1
    
    def _validate_email(self, email: str) -> bool:
        """Validate email format - must contain '@' symbol"""
        return '@' in email and len(email.strip()) > 0
    
    def _validate_password(self, password: str) -> bool:
        """
        Validate password strength:
        - At least 8 characters long
        - Contains at least one digit
        """
        if len(password) < 8:
            return False
        
        # Check if password contains at least one digit
        return any(char.isdigit() for char in password)
    
    def _email_exists(self, email: str) -> bool:
        """Check if email already exists in the system"""
        return any(user['email'].lower() == email.lower() for user in self.users.values())
    
    def _find_user_by_email(self, email: str) -> tuple[int, Dict[str, Any]] | tuple[None, None]:
        """Find user by email and return (user_id, user_data) or (None, None)"""
        for user_id, user_data in self.users.items():
            if user_data['email'].lower() == email.lower():
                return user_id, user_data
        return None, None
    
    def register(self, email: str, name: str, password: str) -> Dict[str, Any]:
        """
        Register a new user with validation checks
        
        Args:
            email: user's email address
            name: user's full name
            password: chosen password
            
        Returns:
            dict: Success or error response with message and user_id if successful
        """
        # Validate email format
        if not self._validate_email(email):
            return {
                "status": "error", 
                "message": "Invalid email format. Email must contain '@' symbol"
            }
        
        # Check if email already exists
        if self._email_exists(email):
            return {
                "status": "error", 
                "message": "User email already taken"
            }
        
        # Validate password strength
        if not self._validate_password(password):
            return {
                "status": "error", 
                "message": "Password must be at least 8 characters long and contain at least one digit"
            }
        
        # Validate name is not empty
        if not name.strip():
            return {
                "status": "error", 
                "message": "Name cannot be empty"
            }
        
        # Create new user
        user_id = self.next_user_id
        self.users[user_id] = {
            "email": email.strip(),
            "name": name.strip(),
            "password": password,
            "is_admin": False
        }
        self.next_user_id += 1
        
        return {
            "status": "success", 
            "message": "User registered successfully", 
            "user_id": user_id
        }
    
    def login(self, email: str, password: str) -> Dict[str, Any]:
        """
        Authenticate user login
        
        Args:
            email: user's email
            password: user's password
            
        Returns:
            dict: Success or error response with user_id if successful
        """
        user_id, user_data = self._find_user_by_email(email)
        
        # Check if user exists and password matches
        if user_data is None or user_data['password'] != password:
            return {
                "status": "error", 
                "message": "Invalid email or password"
            }
        
        return {
            "status": "success", 
            "message": "Login successful", 
            "user_id": user_id
        }
    
    def remove_user(self, user_id: int) -> Dict[str, Any]:
        """
        Remove a user by their ID
        
        Args:
            user_id: the unique ID of the user to be removed
            
        Returns:
            dict: Success or error response
        """
        if user_id not in self.users:
            return {
                "status": "error", 
                "message": "User not found"
            }
        
        del self.users[user_id]
        return {
            "status": "success", 
            "message": "User removed successfully"
        }
    
    # Bonus Challenge Functions
    
    def list_users(self) -> Dict[str, Any]:
        """
        List all users with their id, email, and name (excluding passwords)
        
        Returns:
            dict: Success response with users list or empty list
        """
        users_list = []
        for user_id, user_data in self.users.items():
            users_list.append({
                "id": user_id,
                "email": user_data["email"],
                "name": user_data["name"],
                "is_admin": user_data["is_admin"]
            })
        
        return {
            "status": "success", 
            "message": f"Retrieved {len(users_list)} users", 
            "users": users_list
        }
    
    def update_password(self, user_id: int, old_password: str, new_password: str) -> Dict[str, Any]:
        """
        Update user's password with validation
        
        Args:
            user_id: the unique ID of the user
            old_password: current password for verification
            new_password: new password to set
            
        Returns:
            dict: Success or error response
        """
        # Check if user exists
        if user_id not in self.users:
            return {
                "status": "error", 
                "message": "User not found"
            }
        
        user_data = self.users[user_id]
        
        # Verify old password
        if user_data['password'] != old_password:
            return {
                "status": "error", 
                "message": "Current password is incorrect"
            }
        
        # Validate new password strength
        if not self._validate_password(new_password):
            return {
                "status": "error", 
                "message": "New password must be at least 8 characters long and contain at least one digit"
            }
        
        # Check if new password is different from old password
        if old_password == new_password:
            return {
                "status": "error", 
                "message": "New password must be different from current password"
            }
        
        # Update password
        self.users[user_id]['password'] = new_password
        
        return {
            "status": "success", 
            "message": "Password updated successfully"
        }
    
    # Additional utility methods for testing and administration
    
    def get_user_info(self, user_id: int) -> Dict[str, Any]:
        """Get user information (excluding password) by user ID"""
        if user_id not in self.users:
            return {
                "status": "error", 
                "message": "User not found"
            }
        
        user_data = self.users[user_id].copy()
        del user_data['password']  # Never return password
        
        return {
            "status": "success", 
            "message": "User found", 
            "user": user_data
        }
    
    def make_admin(self, user_id: int) -> Dict[str, Any]:
        """Make a user an administrator"""
        if user_id not in self.users:
            return {
                "status": "error", 
                "message": "User not found"
            }
        
        self.users[user_id]['is_admin'] = True
        return {
            "status": "success", 
            "message": "User promoted to administrator"
        }
