from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
import io
from predictor import predict
from advisor import get_treatment_advice
app = FastAPI(title="PlantDoc API", version="1.0.0")
# Allow React frontend (Vite runs on port 5173)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
def root():
    return {"message": "🌿 PlantDoc API is running!"}
@app.get("/health")
def health():
    return {"status": "ok"}
@app.post("/diagnose")
async def diagnose(file: UploadFile = File(...)):
    # Validate file is an image
    if not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail="Invalid file type. Please upload a JPG, PNG or WEBP image."
        )
    try:
        # Read image bytes and convert to PIL Image
        contents = await file.read()
        image = Image.open(io.BytesIO(contents)).convert("RGB")
        # Run CNN prediction
        result = predict(image)
        # Get Gemini treatment advice
        advice = get_treatment_advice(
            result["disease"],
            result["severity"],
            result["is_healthy"]
        )
        return {
            "disease": result["disease"],
            "confidence": result["confidence"],
            "severity": result["severity"],
            "is_healthy": result["is_healthy"],
            "advice": advice
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error during diagnosis: {str(e)}")
    

    