from mcp.server.fastmcp import FastMCP

mcp = FastMCP("LocalNotes")

@mcp.tool()
def add_note(note: str) -> str:
    '''
        Adds a note to the local notes storage.
        Args:
            note (str): The note to be added.
        Returns:
            str: Confirmation message.   
    '''
    with open("notes.txt", "a",encoding="utf-8") as f:
        f.write(note + "\n")
    return "Note added successfully."

@mcp.tool()
def read_notes() -> str:
    '''
        Retrieves all notes from the local notes storage.
        Returns:
            str: All notes concatenated into a single string.   
    '''
    try:
        with open("notes.txt", "r",encoding="utf-8") as f:
            notes = f.readlines()
        return "".join(notes)
    except FileNotFoundError:
        return "No notes found."
    
if __name__ == "__main__":
    mcp.run()