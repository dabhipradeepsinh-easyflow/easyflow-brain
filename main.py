import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI()

# --- SECURITY: Allow your App to talk to this API ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For production, you can restrict this to your domain
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "EasyFlow Brain is Online", "strategy": "Aayush"}

@app.post("/calculate_projection")
def calculate_projection(data: dict):
    # This is where your Aayush Strategy logic lives
    net_worth = data.get("net_worth", 0)
    monthly_investment = data.get("monthly_investment", 0)
    
    # Example: 3-Year Projection at 12% annually
    # Simple formula: Future Value = P(1+r)^t + PMT * [((1+r)^n - 1) / r]
    # For simplicity in v0.1:
    projected = (net_worth + (monthly_investment * 36)) * 1.12 
    
    return {
        "net_worth": net_worth,
        "projected_3yr": round(projected, 2)
    }

if __name__ == "__main__":
    # Render sets the PORT environment variable automatically
    port = int(os.environ.get("PORT", 8000))
    # Use 0.0.0.0 to make the server accessible externally
    uvicorn.run(app, host="0.0.0.0", port=port)