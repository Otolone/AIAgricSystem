🌿 AIAgricSystem

AI-powered plant disease detection system using CNN (Tomato Leaf Classification).

📦 Project Structure
AIAgricSystem/
│
├── vision/
│   ├── train_cnn.py        # First-stage CNN training script
│   ├── model.py            # Model architecture utilities
│   ├── predict.py          # Inference script
│
├── ai/
│   ├── train_model.py      # Second-stage training / refinement
│
├── main.py                 # Entry point for running the system
├── dataset/
└── requirements.txt
⚙️ Setup
1. Clone repository
git clone https://github.com/Otolone/AIAgricSystem.git
cd AIAgricSystem
2. Install dependencies
pip install -r requirements.txt
🧠 Training Pipeline (IMPORTANT)

Before running main.py, you MUST train the model in two stages:

🔹 Step 1: Train base CNN model
python vision/train_cnn.py
What this does:
Loads dataset (Tomato leaf images)
Builds CNN architecture
Performs initial training
Saves intermediate model weights
🔹 Step 2: Train/refine final model
python ai/train_model.py
What this does:
Loads pretrained CNN from Step 1
Performs additional training / fine-tuning
Optimizes final model performance
Produces final .h5 model file
🚀 Running the Application

After completing BOTH training steps:

python main.py
This will:
Load the trained model
Accept input images
Predict plant disease type
Return classification result
🔮 Prediction (Optional standalone)
python vision/predict.py --image path/to/image.jpg
📊 Dataset

Use PlantVillage dataset (Tomato subset recommended):

Place dataset inside:
dataset/
⚠️ Important Notes
You MUST run training in this order:
vision/train_cnn.py
ai/train_model.py
main.py will NOT work without both stages completed
The final trained .h5 model is generated locally and not stored in GitHub