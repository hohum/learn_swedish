"""Day 4. An MCP server with the office's meeting rooms. agent.py starts it; you need not run it yourself."""
from mcp.server.fastmcp import FastMCP

server = FastMCP("rooms")
bookings = {("Skagen", "10:00"): "Gunilla"}


@server.tool()
def free_rooms(time: str) -> list[str]:
    """List the meeting rooms that are free at a time such as 10:00."""
    return [room for room in ("Skagen", "Marstrand", "Smögen") if (room, time) not in bookings]


# >>> Add a tool `book_room(room: str, time: str, name: str) -> str`. Refuse if the room is taken; otherwise save the
# >>> booking in `bookings` and return "Booked <room> at <time> for <name>". The docstring tells the model when to use it.
@server.tool()
def book_room(room: str, time: str, name: str) -> str:
    """Book a free meeting room at a time such as 10:00, in a person's name."""
    if (room, time) in bookings:
        return f"{room} is already taken at {time} by {bookings[room, time]}"
    bookings[room, time] = name
    return f"Booked {room} at {time} for {name}"
# <<<


if __name__ == "__main__":
    server.run()
