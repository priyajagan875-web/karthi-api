from app import app 
def test_health():    
    r = app.test_client().get("/health")    
    assert r.status_code == 200 
def test_add_note():    
    r = app.test_client().post("/karthi", json={"text": "hello"})    
    assert r.status_code == 201