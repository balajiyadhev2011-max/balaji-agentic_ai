from dataclasses import dataclass

@dataclass
class User:
    """
    represents a application user

    """
            
    user_id: str
    name: str
    email: str
        

    def __post_init__(self):

        if not self.user_id:
            raise ValueError("user ID cannot be empty.")

        if not self.name:
            raise ValueError("name cannot be empty.")

        if not self.email:
            raise ValueError("email cannot be empty.")

        