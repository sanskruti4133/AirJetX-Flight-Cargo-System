from knowledge_base import flight_knowledge, cargo_knowledge
from datetime import datetime

def suggest_flight(source, destination, passengers, travel_class, travel_date):
    travel_date_str = travel_date.strftime('%Y-%m-%d')
    for flight in flight_knowledge:
        if (flight["source"].lower() == source.lower() and
            flight["destination"].lower() == destination.lower() and
            travel_class.lower() in [c.lower() for c in flight["class"]] and
            passengers <= flight["capacity"] and
            travel_date_str in flight["available_dates"]):
            return f"{flight['flight_no']} - {flight['source']} to {flight['destination']} ({travel_class})"
    return "No suitable flight found for the given criteria."

def suggest_cargo(source, destination, weight, cargo_type, travel_date):
    travel_date_str = travel_date.strftime('%Y-%m-%d')
    cargo_type = cargo_type.lower()
    for cargo in cargo_knowledge:
        if (cargo["source"].lower() == source.lower() and
            cargo["destination"].lower() == destination.lower() and
            cargo_type in [ctype.lower() for ctype in cargo["cargo_types"]] and
            weight <= cargo["max_weight"] and
            travel_date_str in cargo["available_dates"]):
            return f"{cargo['cargo_id']} - {cargo['source']} to {cargo['destination']} ({cargo_type.capitalize()})"
    return "No suitable cargo flight found for the given criteria."
