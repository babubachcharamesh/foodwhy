# 🧬 BioNourish: The Molecular Science of Food

Welcome to **BioNourish**! This interactive Streamlit application explores the molecular mechanisms of human nutrition through interactive biochemical pathways, molecular structure viewers, and educational content. From cellular respiration to gut microbiome metabolism, discover how food powers life at the molecular level.

## Features Let’s Explore!

- **⚡ Energy Metabolism**: Detailed stages of Glycolysis, Pyruvate Oxidation, Citric Acid Cycle, and Oxidative Phosphorylation.
- **🧪 Essential Nutrients**: Dive deep into Macronutrients, Vitamins, Minerals, and Water.
- **🦠 Gut Microbiome**: Understand the role of our 100 trillion gut microbes.
- **🧬 DNA & Repair**: Explore how our genetic material is maintained.
- **🧠 Neurochemistry**: Delve into the brain's energy metabolism and neurotransmitters.
- **⚠️ Starvation Physiology**: Learn about the body's incredible metabolic adaptations during fasting.
- **🔬 Interactive Lab**: Use our ATP Calculator, Molecular Viewer, and Pathway Simulator!

## Local Installation

To run BioNourish locally, you'll need Python 3.9+ installed.

1. Clone or download this repository.
2. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   streamlit run main.py
   ```

## 🚀 Deployment to Streamlit Community Cloud

This app is fully prepared to be deployed directly to [Streamlit Community Cloud](https://streamlit.io/cloud).

### Deployment Steps:

1. **Push your code to GitHub:**
   Ensure `main.py`, `requirements.txt`, and this `README.md` are in a public or private GitHub repository.

2. **Log into Streamlit Community Cloud:**
   Go to [share.streamlit.io](https://share.streamlit.io/) and log in with your GitHub account.

3. **Deploy the App:**
   - Click on the **"New app"** button.
   - Select the **GitHub repository** containing your code.
   - Select the branch (usually `main` or `master`).
   - For **Main file path**, enter `main.py`.
   - Click **Deploy!**

4. **Watch it Go Live!**
   Streamlit Cloud will automatically read your `requirements.txt`, install dependencies, and launch your application. Once deployment is complete, you'll be given a public URL to share your app with the world!

## Built With

- [Streamlit](https://streamlit.io/)
- [Pandas](https://pandas.pydata.org/)
- [Plotly](https://plotly.com/)
- [Pillow](https://python-pillow.org/)
- [Streamlit Lottie](https://github.com/andfanilo/streamlit-lottie)
