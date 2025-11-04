from fastapi import FastAPI, Query
from fastapi.responses import PlainTextResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow local browser requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/coach/stats")
async def coach_stats(coach_id: str = Query(None)):
    return {
        "total_children": 120,
        "avg_attendance": 91.4,
        "assessments_done": 342,
        "home_visits": 14,
        "upcoming_sessions": 3
    }


@app.get("/api/coach/profile")
async def coach_profile(coach_id: str = Query(None)):
    # Return a mock coach profile
    return {"id": coach_id or "1", "name": "Coach Aman", "email": "aman@yultimate.org"}

@app.get("/api/coach/activities")
async def coach_activities(coach_id: str = Query(None), limit: int = 5):
    return [
        {"date": "2025-11-04", "type": "LSAS Assessment", "child": "Arjun Kumar", "status": "Completed"},
        {"date": "2025-11-03", "type": "Attendance", "child": "Ravi Gupta", "status": "Recorded"},
        {"date": "2025-11-02", "type": "Home Visit", "child": "Neha Singh", "status": "Pending"}
    ][:limit]

@app.get("/api/coach/notifications")
async def coach_notifications(coach_id: str = Query(None), limit: int = 5):
    return [
        {"type": "assessment", "message": "LSAS assessment due for 8 children", "time": "1 hr ago"},
        {"type": "attendance", "message": "Missing attendance on Oct 30", "time": "2 hrs ago"},
        {"type": "visit", "message": "Home visit scheduled for Arjun Kumar", "time": "Yesterday"}
    ][:limit]


@app.get("/api/matches/live")
async def matches_live():
    return [
        {"id": 101, "team1": "City Falcons", "team2": "River Hawks", "team1_score": 7, "team2_score": 6, "venue": "Community A", "status": "live", "time": "10:15"},
        {"id": 102, "team1": "Mountain Eagles", "team2": "Valley Vipers", "team1_score": 3, "team2_score": 3, "venue": "Stadium B", "status": "live", "time": "11:00"}
    ]


@app.get("/api/matches/upcoming/today")
async def matches_upcoming_today():
    return [
        {"id": 201, "team1": "City Falcons", "team2": "River Hawks", "venue": "Community A", "time": "09:00", "status": "scheduled"},
        {"id": 202, "team1": "Mountain Eagles", "team2": "Valley Vipers", "venue": "Stadium B", "time": "11:00", "status": "scheduled"}
    ]


@app.get("/api/matches/{match_id}")
async def match_detail(match_id: int):
    return {"id": match_id, "team1": "City Falcons", "team2": "River Hawks", "team1_score": 7, "team2_score": 6, "venue": "Community A", "status": "live", "date": "2025-11-04", "time": "10:15", "tournament": "City Cup", "notes": "Close match"}


@app.get("/api/matches/recent_results")
async def matches_recent_results(limit: int = Query(10)):
    return [
        {"id": 301, "team1": "City Falcons", "team2": "River Hawks", "team1_score": 12, "team2_score": 9, "venue": "Community A", "date": "2025-11-03", "tournament": "City Cup"},
        {"id": 302, "team1": "Mountain Eagles", "team2": "Valley Vipers", "team1_score": 8, "team2_score": 10, "venue": "Stadium B", "date": "2025-11-02", "tournament": "Regional Cup"}
    ][:limit]


@app.get("/api/matches/{match_id}/players")
async def match_players(match_id: int):
    return [
        {"id": 1, "name": "Arjun Kumar", "team": "City Falcons"},
        {"id": 2, "name": "Ravi Gupta", "team": "River Hawks"},
        {"id": 3, "name": "Neha Singh", "team": "City Falcons"}
    ]


@app.post("/api/matches/update_score")
async def update_score(payload: dict):
    # In a real backend update DB and broadcast; here return success
    return {"status": "ok", "updated": payload}

@app.get("/api/coach/reports/attendance_trend")
async def attendance_trend(coach_id: str = Query(None)):
    return {"labels": ["Week 1", "Week 2", "Week 3", "Week 4"], "values": [88, 90, 92, 91]}

@app.get("/api/coach/reports/lsas_trend")
async def lsas_trend(coach_id: str = Query(None)):
    return {"labels": ["Respect", "Teamwork", "Fair Play", "Self-Control", "Communication"], "values": [3.6, 3.8, 3.4, 3.9, 3.7]}

@app.get("/api/coach/reports/stats")
async def report_stats(coach_id: str = Query(None)):
    return {"total_sessions": 24, "avg_attendance": 89.3, "total_assessments": 42, "total_visits": 12}

@app.get("/api/coach/reports/lsas_average")
async def lsas_average(coach_id: str = Query(None)):
    return {"labels": ["Respect", "Teamwork", "Fair Play", "Self-Control", "Communication"], "values": [3.6, 3.5, 3.4, 3.7, 3.8]}

@app.get("/api/coach/reports/gender_distribution")
async def gender_distribution(coach_id: str = Query(None)):
    return {"labels": ["Male", "Female"], "values": [58, 42]}

@app.get("/api/coach/reports/program_participation")
async def program_participation(coach_id: str = Query(None)):
    return {"labels": ["Foundation", "Intermediate", "Advanced"], "values": [65, 52, 39]}

@app.get("/api/coach/reports/performance_summary")
async def performance_summary(coach_id: str = Query(None)):
    return [
        {"name": "Arjun Kumar", "program": "Foundation", "attendance": 92.0, "avg_lsas": 3.8, "sessions": 12, "progress": "Improving"},
        {"name": "Ravi Gupta", "program": "Intermediate", "attendance": 85.4, "avg_lsas": 3.2, "sessions": 10, "progress": "Consistent"},
        {"name": "Neha Singh", "program": "Advanced", "attendance": 78.9, "avg_lsas": 2.9, "sessions": 8, "progress": "Needs Attention"}
    ]

@app.get("/api/coach/children")
async def coach_children(coach_id: str = Query(None), program: str = '', community: str = '', search: str = ''):
    children = [
        {"id": 1, "name": "Arjun Kumar", "gender": "Male", "age": 12, "school": "St. Mary's School", "program": "Foundation", "attendance": 92},
        {"id": 2, "name": "Ravi Gupta", "gender": "Male", "age": 13, "school": "Govt High School", "program": "Intermediate", "attendance": 85},
        {"id": 3, "name": "Neha Singh", "gender": "Female", "age": 11, "school": "Little Flower School", "program": "Advanced", "attendance": 79}
    ]
    # simple filter
    if search:
        children = [c for c in children if search.lower() in c['name'].lower()]
    return children


@app.get("/api/coach/assessments")
async def coach_assessments(coach_id: str = Query(None), limit: int = 10):
    return [
        {"date": "2025-10-30", "child_name": "Arjun Kumar", "respect": 4, "teamwork": 3, "fair_play": 4, "self_control": 3, "communication": 4},
        {"date": "2025-10-15", "child_name": "Ravi Gupta", "respect": 3, "teamwork": 3, "fair_play": 3, "self_control": 3, "communication": 3}
    ][:limit]

@app.get("/api/child/{child_id}")
async def child_profile(child_id: int):
    return {"id": child_id, "name": "Arjun Kumar", "gender": "Male", "age": 12, "school": "St. Mary's School", "program": "Foundation", "attendance": 92}

@app.get("/api/child/{child_id}/attendance")
async def child_attendance(child_id: int):
    return [
        {"date": "2025-11-01", "session_type": "Morning Session", "status": "Present"},
        {"date": "2025-10-30", "session_type": "Evening Session", "status": "Present"},
        {"date": "2025-10-28", "session_type": "Morning Session", "status": "Absent"}
    ]

@app.get("/api/child/{child_id}/lsas")
async def child_lsas(child_id: int):
    return [
        {"date": "2025-10-30", "respect": 4, "teamwork": 3, "fair_play": 4, "self_control": 3, "communication": 4},
        {"date": "2025-10-15", "respect": 3, "teamwork": 3, "fair_play": 3, "self_control": 3, "communication": 3}
    ]

@app.get("/api/child/{child_id}/visits")
async def child_visits(child_id: int):
    return [
        {"date": "2025-10-28", "location": "123 Main Street, Community A", "notes": "Discussed attendance improvement with parents"}
    ]

@app.get("/api/child/{child_id}/transfers")
async def child_transfers(child_id: int):
    return [
        {"date": "2025-09-01", "from_community": "Community B", "to_community": "Community A", "reason": "Family relocation"}
    ]


@app.post("/api/lsas")
async def submit_lsas(payload: dict):
    # Accepts LSAS submission
    return {"status": "ok", "id": 123}


@app.post("/api/visits")
async def submit_visit(payload: dict):
    return {"status": "ok", "id": 321}


@app.put("/api/notifications/{notif_id}/read")
async def mark_notification_read(notif_id: int):
    return {"status": "ok", "id": notif_id}


@app.put("/api/coach/notifications/mark-all-read")
async def mark_all_notifications_read(coach_id: str = Query(None)):
    return {"status": "ok"}

@app.get("/api/coach/reports/export")
async def export_report(format: str = Query('csv')):
    # return a small CSV sample or a tiny PDF placeholder
    csv = "Name,Program,Attendance,AvgLSAS,Progress\nArjun Kumar,Foundation,92,3.8,Improving\nRavi Gupta,Intermediate,85,3.2,Consistent\n"
    if format.lower() == 'pdf':
        pdf = b"%PDF-1.1\n1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 200 200] /Contents 4 0 R >>\nendobj\n4 0 obj\n<< /Length 44 >>\nstream\nBT /F1 24 Tf 50 150 Td (Report) Tj ET\nendstream\nendobj\nxref\n0 5\n0000000000 65535 f \n0000000010 00000 n \n0000000061 00000 n \n0000000115 00000 n \n0000000170 00000 n \ntrailer\n<< /Root 1 0 R /Size 5 >>\nstartxref\n235\n%%EOF"
        return PlainTextResponse(content=pdf, media_type='application/pdf')
    return PlainTextResponse(csv, media_type='text/csv')


@app.get("/api/coach/children/export")
async def export_children(format: str = Query('csv')):
    # simple CSV for children
    csv = "id,Name,Gender,Age,School,Program,Attendance\n1,Arjun Kumar,Male,12,St. Mary's School,Foundation,92\n2,Ravi Gupta,Male,13,Govt High School,Intermediate,85\n"
    if format.lower() == 'pdf':
        # return a tiny placeholder PDF (minimal valid PDF)
        pdf = b"%PDF-1.1\n1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 200 200] /Contents 4 0 R >>\nendobj\n4 0 obj\n<< /Length 44 >>\nstream\nBT /F1 24 Tf 50 150 Td (Export) Tj ET\nendstream\nendobj\nxref\n0 5\n0000000000 65535 f \n0000000010 00000 n \n0000000061 00000 n \n0000000115 00000 n \n0000000170 00000 n \ntrailer\n<< /Root 1 0 R /Size 5 >>\nstartxref\n235\n%%EOF"
        return PlainTextResponse(content=pdf, media_type='application/pdf')
    # default to csv
    return PlainTextResponse(csv, media_type='text/csv')


@app.post("/api/child/{child_id}/remove")
async def remove_child(child_id: int):
    # Mock removal action — in a real backend this would update DB
    return {"status": "removed", "child_id": child_id}


@app.get("/api/coach/upcoming_games")
async def upcoming_games(coach_id: str = Query(None), limit: int = 5):
    return [
        {"date": "2025-11-10", "opponent": "City Falcons", "location": "Community A Ground", "time": "09:00 AM", "status": "Scheduled"},
        {"date": "2025-11-15", "opponent": "River Hawks", "location": "Stadium B", "time": "03:00 PM", "status": "Scheduled"},
        {"date": "2025-11-20", "opponent": "Mountain Eagles", "location": "Community C Field", "time": "10:30 AM", "status": "Pending"}
    ][:limit]
