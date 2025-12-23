from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel,Field
from typing import List

mcp = FastMCP("ComplexInputs")

class Person(BaseModel):
    first_name: str = Field(..., description="The person's first name")
    last_name: str = Field(..., description="The person's last name")
    year_of_experience: int = Field(..., description="Years of experience in their field")
    previous_addresses: List[str] = Field(default_factory=list, description="List of previous addresses")

@mcp.tool()
def add_person_member_database(person: Person) -> str:
    '''
        Adds a person to the member database.
        Args:
           first_name (str): The person's first name.
           last_name (str): The person's last name.  
           year_of_experience (int): Years of experience in their field.
           previous_addresses (List[str]): List of previous addresses.
        Returns:
            str: Confirmation message.   
    '''

    # Log the person to log.txt
    with open("log.txt", "a") as f:
        f.write(f"Added {person.first_name} {person.last_name} with "
                f"{person.year_of_experience} years of experience "
                f"and previous addresses: {', '.join(person.previous_addresses)}\n")
    
    return (f"Added {person.first_name} {person.last_name} with "
            f"{person.year_of_experience} years of experience "
            f"and previous addresses: {', '.join(person.previous_addresses)} to the database.")


if __name__ == "__main__":
    mcp.run()