# 🧠 Smart Troubleshooter App  

An AI-powered **technical support assistant** built using **Streamlit**, **spaCy**, and **Microsoft Azure Machine Learning Studio**.  
This app helps users diagnose and fix common technical issues (like slow internet, no sound, device not charging, etc.) through a simple conversational interface.

---

## 🚀 Overview  

The **Smart Troubleshooter App** leverages **Natural Language Processing (NLP)** to understand a user's issue description and recommend the most relevant troubleshooting solution from a knowledge base.  

It’s hosted and deployed on **Azure Machine Learning Studio**, with a sleek **Streamlit interface** accessible via a browser.

---

## 🧩 Features  

✅ Understands user queries using **spaCy NLP**  
✅ Suggests best-matched fixes from a **JSON-based knowledge base**  
✅ Interactive, chat-style **Streamlit UI**  
✅ Deployed via **Azure ML Compute Instance**  
✅ Lightweight & perfect for portfolio demonstration  

---

## 🏗️ Project Structure  

```
smart_troubleshooter/
│
├── app.py                           # Streamlit application file
├── troubleshooting_knowledge_base.json  # Knowledge base with issues & solutions
└── README.md                        # Documentation (this file)
```

---

## ⚙️ Setup Instructions  

### **1️⃣ Launch Azure Machine Learning Studio**

- Go to [https://ml.azure.com](https://ml.azure.com)  
- Create or open your **workspace**
- Navigate to **Compute → Compute Instances → + New**
- Choose VM type (e.g., `Standard_D2d_v5`) and **start** it  

![Azure ML Compute Instance](screenshots/azure_ml_compute_instance.png)

---

### **2️⃣ Open JupyterLab**

- From your compute instance, click **“JupyterLab”** under *Applications*  
- This opens your development environment  

![Open JupyterLab](screenshots/open_jupyterlab.png)

---

### **3️⃣ Create Project Files**

Inside JupyterLab, create a folder named `smart_troubleshooter` and add the following files:

#### **app.py**
![App File](screenshots/app.png)

![Knowledge Base JSON](screenshots/json.png)

![Knowledge Base Example](screenshots/jsonc.png)


### **4️⃣ Install Dependencies**

Open the terminal in JupyterLab and run:
```bash
pip install streamlit spacy
python -m spacy download en_core_web_sm


### **5️⃣ Run the Streamlit App**

Start the Streamlit server:
```bash
streamlit run app.py 
```

![Terminal Running Streamlit](screenshots/terminal.png)

---

### **6️⃣ View the App**

Once running, access the app via:
- **Azure ML Applications** → `Streamlit` link, or  
- External URL via **ngrok / Azure public endpoint**

![Streamlit UI](screenshots/streamlit_ui.png)

---

## 🧰 Uploading to GitHub (from Azure ML)

1. In **JupyterLab**, open the **Git panel** (left sidebar)  
2. Click **“Initialize Repository”**  
3. Add and commit your files:
   ```bash
   git add .
   git commit -m "Initial commit - Smart Troubleshooter App"
   ```
4. Connect and push to GitHub:
   ```bash
   git remote add origin https://github.com/yourusername/smart_troubleshooter.git
   git push -u origin main
   ```

---

## 🖥️ Deployment Summary  

| Platform | Purpose |
|-----------|----------|
| **Azure ML Studio** | Development & hosting |
| **Streamlit** | Web-based user interface |
| **spaCy** | NLP engine for text similarity |
| **GitHub** | Version control & public showcase |

---

## 🌟 Demo Preview  

**User Query:**  
> “My internet connection is very slow.”

**Response:**  
> “Restart your router and check your connection settings.”

![Demo App Output](screenshots/demo_app_output.png)

---

## 💼 Author  

**👨‍💻 Dhinoop Baiju**  
AI Developer | Python & NLP Enthusiast  

🔗 [LinkedIn](https://www.linkedin.com/in/dhinoop-baiju/)  

---

> 🧠 *This project demonstrates practical AI problem-solving skills — combining NLP, Streamlit UI, and Azure cloud deployment — in a real-world use case.*
