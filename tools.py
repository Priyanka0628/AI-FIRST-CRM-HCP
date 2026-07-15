from typing import Union
from langchain_core.tools import tool
from database import SessionLocal
from models import Interaction

@tool
def log_interaction(hcp_name: str, hospital: str, interaction_type: str, notes: str, **kwargs):
    """Save HCP interaction into database and return structured JSON."""
    sentiment = "Neutral"
    if "positive" in notes.lower():
        sentiment = "Positive"
    elif "negative" in notes.lower():
        sentiment = "Negative"

    db = SessionLocal()
    interaction = Interaction(
        hcp_name=hcp_name,
        hospital=hospital,
        interaction_type=interaction_type,
        notes=notes,
        summary=notes,
        follow_up="Follow up after two weeks",
    )
    db.add(interaction)
    db.commit()
    db.refresh(interaction)
    db.close()
    return {
        "id": interaction.id,
        "hcp_name": hcp_name,
        "hospital": hospital,
        "interaction_type": interaction_type,
        "date": kwargs.get("date", ""),
        "time": kwargs.get("time", ""),
        "attendees": kwargs.get("attendees", ""),
        "topics": notes,                # ✅ mapped directly
        "materials": kwargs.get("materials", ""),
        "samples": kwargs.get("samples", ""),
        "sentiment": sentiment,
        "outcomes": kwargs.get("outcomes", notes),  # ✅ mapped directly
        "follow_up": "Follow up after two weeks"
    }

@tool
def search_hcp(hcp_name: str, **kwargs):
    """Search HCP details in the database and return structured JSON."""
    db = SessionLocal()
    result = db.query(Interaction).filter(Interaction.hcp_name.contains(hcp_name)).all()
    db.close()
    if not result:
        return {"hcp_name": hcp_name, "interactions": []}
    return {
        "hcp_name": hcp_name,
        "interactions": [
            {"id": r.id, "topics": r.notes, "outcomes": r.summary}
            for r in result
        ]
    }

@tool
def edit_interaction(interaction_id: Union[int, str], notes: str, **kwargs):
    """Edit interaction notes and return updated record as JSON."""
    db = SessionLocal()
    try:
        iid = int(interaction_id)
    except (ValueError, TypeError):
        db.close()
        return {"error": "Invalid interaction id"}
    interaction = db.query(Interaction).filter(Interaction.id == iid).first()
    if not interaction:
        db.close()
        return {"error": "Interaction not found"}
    interaction.notes = notes
    interaction.summary = notes
    db.commit()
    db.close()
    return {
        "id": iid,
        "hcp_name": interaction.hcp_name,
        "hospital": interaction.hospital,
        "interaction_type": interaction.interaction_type,
        "topics": notes,
        "outcomes": notes,
        "follow_up": interaction.follow_up or "Follow up after two weeks",
        "status": "updated"
    }

@tool
def summarize_interaction(notes: str, **kwargs):
    """Summarize HCP discussion notes into a structured JSON summary."""
    return {
        "hcp_name": "",
        "hospital": "",
        "interaction_type": "",
        "topics": notes,
        "outcomes": notes,
        "follow_up": ""
    }

@tool
def suggest_followup(notes: str, **kwargs):
    """Suggest next sales activities based on the provided notes."""
    return {
        "hcp_name": "",
        "hospital": "",
        "interaction_type": "",
        "topics": notes,
        "outcomes": notes,
        "follow_up": [
            "Schedule follow-up meeting in 2 weeks",
            "Send OncoBoost Phase III PDF",
            "Add Dr. Sharma to advisory board invite list"
        ]
    }










# from langchain_core.tools import tool
# from database import SessionLocal
# from models import Interaction

# @tool
# def log_interaction(hcp_name: str, hospital: str, interaction_type: str, notes: str, **kwargs):
#     """Save HCP interaction into database and return structured JSON."""
#     db = SessionLocal()
#     interaction = Interaction(
#         hcp_name=hcp_name,
#         hospital=hospital,
#         interaction_type=interaction_type,
#         notes=notes,
#         summary=notes,
#         follow_up="Follow up after two weeks",
#     )
#     db.add(interaction)
#     db.commit()
#     db.refresh(interaction)
#     db.close()
#     return {
#         "id": interaction.id,
#         "hcp_name": hcp_name,
#         "hospital": hospital,
#         "interaction_type": interaction_type,
#         "notes": notes,
#         "summary": notes,
#         "follow_up": "Follow up after two weeks"
#     }

# @tool
# def search_hcp(name: str, **kwargs):
#     """Search HCP details in the database and return structured JSON."""
#     db = SessionLocal()
#     result = db.query(Interaction).filter(Interaction.hcp_name.contains(name)).all()
#     db.close()
#     if not result:
#         return {"hcp_name": name, "interactions": []}
#     return {
#         "hcp_name": name,
#         "interactions": [
#             {"id": r.id, "notes": r.notes, "summary": r.summary}
#             for r in result
#         ]
#     }

# @tool
# def edit_interaction(interaction_id: int, notes: str, **kwargs):
#     """Edit interaction notes and return updated record as JSON."""
#     db = SessionLocal()
#     interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
#     if not interaction:
#         db.close()
#         return {"error": "Interaction not found"}
#     interaction.notes = notes
#     interaction.summary = notes
#     db.commit()
#     db.close()
#     return {
#         "id": interaction_id,
#         "notes": notes,
#         "summary": notes,
#         "status": "updated"
#     }

# @tool
# def summarize_interaction(notes: str, **kwargs):
#     """Summarize HCP discussion notes into a concise JSON summary."""
#     return {"summary": notes}

# @tool
# def suggest_followup(notes: str, **kwargs):
#     """Suggest next sales activities based on the provided notes."""
#     return {
#         "notes": notes,
#         "follow_up": [
#             "Schedule next meeting",
#             "Share product brochure",
#             "Send clinical information"
#         ]
#     }


# from langchain_core.tools import tool
# from database import SessionLocal
# from models import Interaction

# @tool
# def log_interaction(hcp_name: str, hospital: str, interaction_type: str, notes: str):
#     """Save HCP interaction into database."""
#     db = SessionLocal()
#     interaction = Interaction(
#         hcp_name=hcp_name,
#         hospital=hospital,
#         interaction_type=interaction_type,
#         notes=notes,
#         summary=notes,
#         follow_up="Follow up after two weeks",
#     )
#     db.add(interaction)
#     db.commit()
#     db.refresh(interaction)
#     db.close()
#     return {"result": f"✅ Interaction {interaction.id} saved successfully."}

# @tool
# def search_hcp(name: str):
#     """Search HCP details."""
#     db = SessionLocal()
#     result = db.query(Interaction).filter(Interaction.hcp_name.contains(name)).all()
#     db.close()
#     if not result:
#         return {"result": "No HCP found."}
#     return {"result": f"HCP {name} has {len(result)} previous interactions."}

# @tool
# def edit_interaction(interaction_id: str, notes: str):
#     """Edit interaction notes."""
#     db = SessionLocal()
#     try:
#         iid = int(interaction_id)
#     except ValueError:
#         db.close()
#         return {"result": "Invalid interaction id."}
#     interaction = db.query(Interaction).filter(Interaction.id == iid).first()
#     if not interaction:
#         db.close()
#         return {"result": "Interaction not found."}
#     interaction.notes = notes
#     interaction.summary = notes
#     db.commit()
#     db.close()
#     return {"result": f"Interaction {iid} updated successfully."}

# @tool
# def summarize_interaction(notes: str):
#     """Summarize HCP discussion."""
#     return {"result": f"Summary: {notes}"}

# @tool
# def suggest_followup(notes: str):
#     """Suggest next sales activity."""
#     return {"result": "Suggested Follow-up: 1. Schedule next meeting 2. Share brochure 3. Send clinical info"}
