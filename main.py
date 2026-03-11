import textwrap
import streamlit as st
import pandas as pd
import numpy as np
from PIL import Image
import requests
from io import BytesIO
import base64
from streamlit_lottie import st_lottie
import json

# Page configuration
st.set_page_config(
    page_title="BioNourish: The Molecular Science of Food",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for stunning design
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;500;700&display=swap');

.main-header {
font-family: 'Orbitron', sans-serif;
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
font-size: 4rem;
font-weight: 900;
text-align: center;
margin-bottom: 0.5rem;
text-shadow: 0 0 30px rgba(102, 126, 234, 0.5);
}

.sub-header {
font-family: 'Rajdhani', sans-serif;
color: #a0aec0;
text-align: center;
font-size: 1.5rem;
margin-bottom: 2rem;
letter-spacing: 3px;
}

.section-title {
font-family: 'Orbitron', sans-serif;
background: linear-gradient(90deg, #f093fb 0%, #f5576c 100%);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
font-size: 2.5rem;
font-weight: 700;
margin: 2rem 0 1rem 0;
border-bottom: 2px solid rgba(240, 147, 251, 0.3);
padding-bottom: 0.5rem;
}

.subsection-title {
font-family: 'Rajdhani', sans-serif;
color: #4fd1c5;
font-size: 1.8rem;
font-weight: 700;
margin: 1.5rem 0 0.5rem 0;
}

.content-text {
font-family: 'Rajdhani', sans-serif;
color: #e2e8f0;
font-size: 1.1rem;
line-height: 1.8;
text-align: justify;
}

.highlight-box {
background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(168, 85, 247, 0.1) 100%);
border-left: 4px solid #6366f1;
padding: 1.5rem;
border-radius: 10px;
margin: 1rem 0;
backdrop-filter: blur(10px);
}

.molecule-card {
background: linear-gradient(145deg, #1a202c 0%, #2d3748 100%);
border-radius: 15px;
padding: 1.5rem;
margin: 1rem 0;
border: 1px solid rgba(99, 102, 241, 0.2);
box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
transition: transform 0.3s ease;
}

.molecule-card:hover {
transform: translateY(-5px);
border-color: rgba(99, 102, 241, 0.5);
}

.chemical-formula {
font-family: 'Courier New', monospace;
background: rgba(0, 0, 0, 0.3);
padding: 0.5rem 1rem;
border-radius: 5px;
color: #4fd1c5;
font-size: 1.1rem;
display: inline-block;
margin: 0.5rem 0;
}

.stTabs [data-baseweb="tab-list"] {
gap: 2rem;
background-color: rgba(26, 32, 44, 0.8);
padding: 1rem;
border-radius: 10px;
}

.stTabs [data-baseweb="tab"] {
height: 50px;
font-family: 'Orbitron', sans-serif;
font-size: 1rem;
color: #a0aec0;
}

.stTabs [aria-selected="true"] {
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
color: white !important;
border-radius: 8px;
}

.metric-card {
background: linear-gradient(135deg, rgba(236, 72, 153, 0.1) 0%, rgba(99, 102, 241, 0.1) 100%);
border: 1px solid rgba(236, 72, 153, 0.3);
border-radius: 10px;
padding: 1rem;
text-align: center;
}

.pathway-step {
background: linear-gradient(90deg, #1a202c 0%, #2d3748 100%);
border-left: 3px solid #4fd1c5;
padding: 1rem;
margin: 0.5rem 0;
border-radius: 0 10px 10px 0;
}

.enzyme-name {
color: #fbbf24;
font-weight: bold;
font-family: 'Courier New', monospace;
}

.cofactor {
color: #f472b6;
font-style: italic;
}

.stButton>button {
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
color: white;
font-family: 'Orbitron', sans-serif;
border: none;
padding: 0.75rem 2rem;
border-radius: 30px;
font-size: 1rem;
transition: all 0.3s ease;
}

.stButton>button:hover {
transform: scale(1.05);
box-shadow: 0 0 20px rgba(102, 126, 234, 0.5);
}

.video-container {
position: relative;
padding-bottom: 56.25%;
height: 0;
overflow: hidden;
max-width: 100%;
background: #000;
border-radius: 10px;
margin: 1rem 0;
}

.info-badge {
display: inline-block;
background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
color: white;
padding: 0.25rem 0.75rem;
border-radius: 20px;
font-size: 0.8rem;
margin: 0.25rem;
font-weight: bold;
}

.reaction-arrow {
color: #4fd1c5;
font-size: 1.5rem;
text-align: center;
margin: 0.5rem 0;
}
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'current_section' not in st.session_state:
    st.session_state.current_section = 0

# Header Section
st.markdown('<h1 class="main-header">🧬 BioNourish</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">THE MOLECULAR ARCHITECTURE OF HUMAN NUTRITION</p>', unsafe_allow_html=True)

# Animated introduction
st.markdown("""
<div style="background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(168, 85, 247, 0.1) 100%); 
padding: 2rem; border-radius: 20px; margin: 2rem 0; border: 1px solid rgba(99, 102, 241, 0.3);">
<h3 style="color: #4fd1c5; font-family: 'Orbitron', sans-serif; text-align: center;">
Journey into the Biochemical Universe Within
</h3>
<p class="content-text" style="text-align: center; font-size: 1.2rem;">
Every bite of food triggers a cascade of molecular events that power the 37 trillion cells in your body. 
Explore the intricate pathways, enzymatic reactions, and quantum mechanical processes that transform 
nutrients into life itself.
</p>
</div>
""", unsafe_allow_html=True)

# Create tabs for main sections
tabs = st.tabs([
    "⚡ Energy Metabolism", 
    "🧪 Essential Nutrients", 
    "🦠 Gut Microbiome", 
    "🧬 DNA & Repair", 
    "🧠 Neurochemistry",
    "⚠️ Starvation Physiology",
    "🎨 Interactive Lab"
])

# Tab 1: Energy Metabolism
with tabs[0]:
    st.markdown('<h2 class="section-title">Cellular Respiration: The Molecular Power Plant</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
<div class="highlight-box">
<h4 style="color: #fbbf24; margin-bottom: 1rem;">The Universal Energy Currency</h4>
<p class="content-text">
Cellular respiration converts glucose and oxygen into ATP (adenosine triphosphate), 
the energy currency of life. This process occurs across <strong>four distinct stages</strong>, 
each with unique enzymatic machinery and subcellular localization.
</p>
</div>
""", unsafe_allow_html=True)
        
        # ATP Stats
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.metric("ATP per Glucose", "32-38", "Efficiency ~40%")
        with c2:
            st.metric("Daily ATP Turnover", "~65 kg", "Body weight equivalent")
        with c3:
            st.metric("Mitochondria per Cell", "100-2,000", "Tissue dependent")
        with c4:
            st.metric("Proton Gradient", "~200 mV", "Electrochemical potential")
    
    with col2:
        st.image("https://kimi-web-img.moonshot.cn/img/cdn-ildfibj.nitrocdn.com/93a20af20dc5297dcafd130a8a58a0933eedc5de.jpg", 
                caption="Cellular Respiration Overview", use_container_width=True)
    
    st.markdown("---")
    
    # Stage I: Glycolysis
    st.markdown('<h3 class="subsection-title">Stage I: Glycolysis (The Cytoplasmic Pathway)</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image("https://kimi-web-img.moonshot.cn/img/microbiologyinfo.com/9aee7727d351e1561740dae4be173f55a3f941c5.jpg", 
                caption="Glycolysis: 10 Enzymatic Steps", use_container_width=True)
    
    with col2:
        st.markdown("""
<div class="molecule-card">
<h4 style="color: #4fd1c5;">Key Regulatory Enzymes</h4>

<div class="pathway-step">
<span class="enzyme-name">Hexokinase/Glucokinase</span><br>
<small>Glucose + ATP → Glucose-6-phosphate + ADP</small><br>
<span class="cofactor">Cofactor: Mg²⁺ | Irreversible step</span>
</div>

<div class="pathway-step">
<span class="enzyme-name">Phosphofructokinase-1 (PFK-1)</span><br>
<small>Fructose-6-P + ATP → Fructose-1,6-bisphosphate + ADP</small><br>
<span class="cofactor">Regulated by ATP/AMP ratios | Committed step</span>
</div>

<div class="pathway-step">
<span class="enzyme-name">Pyruvate Kinase</span><br>
<small>PEP + ADP → Pyruvate + ATP</small><br>
<span class="cofactor">Activated by Fructose-1,6-bisphosphate</span>
</div>

<div style="margin-top: 1rem; padding: 1rem; background: rgba(251, 191, 36, 0.1); border-radius: 8px;">
<strong style="color: #fbbf24;">Net Yield:</strong> 2 ATP (substrate-level) + 2 NADH + 2 Pyruvate
</div>
</div>
""", unsafe_allow_html=True)
    
    # Stage II: Pyruvate Oxidation
    st.markdown('<h3 class="subsection-title">Stage II: Pyruvate Oxidation (The Mitochondrial Gateway)</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image("https://kimi-web-img.moonshot.cn/img/themedicalbiochemistrypage.org/10474e3218f63d2e751d725aea65996a82ad3077.jpg", 
                caption="Pyruvate Dehydrogenase Complex Structure", use_container_width=True)
    
    with col2:
        st.markdown("""
<div class="molecule-card">
<h4 style="color: #f472b6;">The Pyruvate Dehydrogenase Complex (PDC)</h4>
<p class="content-text">
A massive 10-million Dalton molecular machine containing three distinct enzymes:
</p>

<div style="margin: 1rem 0;">
<div class="info-badge">E1: Pyruvate Dehydrogenase</div>
<div class="info-badge">E2: Dihydrolipoyl Transacetylase</div>
<div class="info-badge">E3: Dihydrolipoyl Dehydrogenase</div>
</div>

<h5 style="color: #4fd1c5; margin-top: 1rem;">Required Coenzymes (All from B-vitamins):</h5>
<ul style="color: #e2e8f0;">
<li><strong>Thiamine Pyrophosphate (TPP)</strong> - from Vitamin B1</li>
<li><strong>Lipoic Acid</strong> - cofactor for acetyl transfer</li>
<li><strong>Coenzyme A</strong> - from Pantothenic acid (B5)</li>
<li><strong>FAD</strong> - from Riboflavin (B2)</li>
<li><strong>NAD⁺</strong> - from Niacin (B3)</li>
</ul>

<div class="chemical-formula">
Pyruvate + NAD⁺ + CoA → Acetyl-CoA + NADH + H⁺ + CO₂
</div>
</div>
""", unsafe_allow_html=True)
    
    # Stage III: Krebs Cycle
    st.markdown('<h3 class="subsection-title">Stage III: The Citric Acid Cycle (Krebs Cycle)</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image("https://kimi-web-img.moonshot.cn/img/cdn.kastatic.org/489f7b32cb430dbc5511f8fc8f7f685b45e7b761.png", 
                caption="The Citric Acid Cycle - 8 Steps", use_container_width=True)
    
    with col2:
        st.markdown("""
<div class="molecule-card">
<h4 style="color: #fbbf24;">Cycle Overview</h4>
<p class="content-text">
A circular metabolic pathway in the mitochondrial matrix that completely oxidizes 
acetyl-CoA to CO₂ while generating reduced cofactors for the electron transport chain.
</p>

<h5 style="color: #4fd1c5; margin-top: 1rem;">Key Regulatory Points:</h5>
<div class="pathway-step">
<span class="enzyme-name">Isocitrate Dehydrogenase</span><br>
<small>Rate-limiting | Activated by ADP and Ca²⁺ | Inhibited by ATP</small>
</div>

<div class="pathway-step">
<span class="enzyme-name">α-Ketoglutarate Dehydrogenase</span><br>
<small>Similar architecture to PDC | Requires same 5 coenzymes</small>
</div>

<div style="margin-top: 1rem; padding: 1rem; background: rgba(79, 209, 197, 0.1); border-radius: 8px;">
<strong style="color: #4fd1c5;">Net Yield per Acetyl-CoA:</strong><br>
3 NADH + 1 FADH₂ + 1 GTP + 2 CO₂
</div>
</div>
""", unsafe_allow_html=True)
    
    # Stage IV: Oxidative Phosphorylation
    st.markdown('<h3 class="subsection-title">Stage IV: Oxidative Phosphorylation (The Electron Transport Chain)</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image("https://kimi-web-img.moonshot.cn/img/s3-us-west-2.amazonaws.com/aebb516d16cebe0a1fbe84844c3d1c1b42fa840b.jpg", 
                caption="Electron Transport Chain Complexes", use_container_width=True)
        st.image("https://kimi-web-img.moonshot.cn/img/cdn.rcsb.org/b0d72158c2adc68a9cc52eb63062c9cff6294d4d.gif", 
                caption="ATP Synthase Molecular Structure", use_container_width=True)
    
    with col2:
        st.markdown("""
<div class="molecule-card">
<h4 style="color: #ec4899;">The Respiratory Chain Complexes</h4>

<div class="pathway-step">
<span class="enzyme-name">Complex I (NADH Dehydrogenase)</span><br>
<small>45 subunits | FMN + 8 Fe-S clusters | Pumps 4H⁺ per NADH</small><br>
<span class="cofactor">NADH + H⁺ + CoQ → NAD⁺ + CoQH₂</span>
</div>

<div class="pathway-step">
<span class="enzyme-name">Complex II (Succinate Dehydrogenase)</span><br>
<small>Part of TCA cycle | FAD-dependent | No proton pumping</small><br>
<span class="cofactor">FADH₂ + CoQ → FAD + CoQH₂</span>
</div>

<div class="pathway-step">
<span class="enzyme-name">Complex III (Cytochrome bc₁)</span><br>
<small>Q-cycle mechanism | Rieske Fe-S protein | Pumps 4H⁺</small><br>
<span class="cofactor">CoQH₂ + 2Cyt c(ox) → CoQ + 2Cyt c(red) + 4H⁺</span>
</div>

<div class="pathway-step">
<span class="enzyme-name">Complex IV (Cytochrome c Oxidase)</span><br>
<small>13 subunits | Heme a + Cu centers | Pumps 2H⁺</small><br>
<span class="cofactor">2Cyt c(red) + ½O₂ + 2H⁺ → 2Cyt c(ox) + H₂O</span>
</div>

<div style="margin-top: 1rem; padding: 1rem; background: rgba(236, 72, 153, 0.1); border-radius: 8px;">
<strong style="color: #ec4899;">ATP Synthase (Complex V):</strong><br>
F₀ proton channel (rotating c-ring) + F₁ catalytic head<br>
Proton motive force drives rotation → ATP synthesis<br>
<strong>~2.5 ATP per NADH | ~1.5 ATP per FADH₂</strong>
</div>
</div>
""", unsafe_allow_html=True)
    
    # Video Section
    st.markdown("---")
    st.markdown('<h3 style="color: #4fd1c5; font-family: Orbitron;">📺 Educational Videos</h3>', unsafe_allow_html=True)
    
    vid_col1, vid_col2 = st.columns(2)
    with vid_col1:
        st.markdown("""
<div class="video-container">
<iframe width="100%" height="100%" src="https://www.youtube.com/embed/QeG7ml-5tW8" 
frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; 
gyroscope; picture-in-picture" allowfullscreen></iframe>
</div>
<p style="text-align: center; color: #a0aec0;">Cellular Respiration Animation</p>
""", unsafe_allow_html=True)
    
    with vid_col2:
        st.markdown("""
<div class="video-container">
<iframe width="100%" height="100%" src="https://www.youtube.com/embed/8IlR3jA8zO4" 
frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; 
gyroscope; picture-in-picture" allowfullscreen></iframe>
</div>
<p style="text-align: center; color: #a0aec0;">ATP Synthase: World's Smallest Motor</p>
""", unsafe_allow_html=True)

# Tab 2: Essential Nutrients
with tabs[1]:
    st.markdown('<h2 class="section-title">Essential Nutrients: Molecular Building Blocks</h2>', unsafe_allow_html=True)
    
    # Essential Amino Acids
    st.markdown('<h3 class="subsection-title">Essential Amino Acids (Cannot be Synthesized by Humans)</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image("https://kimi-web-img.moonshot.cn/img/cdn.technologynetworks.com/11f1deea0cb95342a02926e16c5e4b08faff6e45.png", 
                caption="Essential Amino Acid Structures", use_container_width=True)
    
    with col2:
        st.markdown("""
<div class="molecule-card">
<h4 style="color: #fbbf24;">Why These 9 Are Essential</h4>
<p class="content-text">
Humans lack the specific biosynthetic enzymes to produce these amino acids, 
making dietary intake absolutely critical for protein synthesis and metabolic functions.
</p>

<div style="margin-top: 1rem;">
<div class="info-badge">Histidine</div>
<div class="info-badge">Isoleucine</div>
<div class="info-badge">Leucine</div>
<div class="info-badge">Lysine</div>
<div class="info-badge">Methionine</div>
<div class="info-badge">Phenylalanine</div>
<div class="info-badge">Threonine</div>
<div class="info-badge">Tryptophan</div>
<div class="info-badge">Valine</div>
</div>
</div>
""", unsafe_allow_html=True)
    
    # Detailed Amino Acid Table
    aa_data = {
        "Amino Acid": ["Histidine", "Isoleucine", "Leucine", "Lysine", "Methionine", "Phenylalanine", "Threonine", "Tryptophan", "Valine"],
        "Structure": ["C₆H₉N₃O₂", "C₆H₁₃NO₂", "C₆H₁₃NO₂", "C₆H₁₄N₂O₂", "C₅H₁₁NO₂S", "C₉H₁₁NO₂", "C₄H₉NO₃", "C₁₁H₁₂N₂O₂", "C₅H₁₁NO₂"],
        "Unique Function": ["Histamine precursor", "BCAA, mTOR signaling", "Potent mTOR activator", "Collagen cross-linking", "Universal methyl donor", "Tyrosine precursor", "O-glycosylation sites", "Serotonin precursor", "BCAA, glucogenic"],
        "Deficiency": ["Immune dysfunction", "Maple syrup urine disease", "Sarcopenia", "Poor collagen formation", "Fatty liver, neural issues", "PKU (neurological)", "Intestinal barrier issues", "Depression, pellagra", "Neurological impairment"]
    }
    
    df_aa = pd.DataFrame(aa_data)
    st.dataframe(df_aa, use_container_width=True, hide_index=True)
    
    st.markdown("---")
    
    # Vitamin Coenzymes
    st.markdown('<h3 class="subsection-title">Vitamin-Derived Coenzymes: Catalytic Powerhouses</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image("https://kimi-web-img.moonshot.cn/img/cdn.ps.emap.com/11f4a38fe3e9110e40ee98db7c1ea148af0023bf.png", 
                caption="B-Complex Vitamin Structures", use_container_width=True)
        st.image("https://kimi-web-img.moonshot.cn/img/pubchem.ncbi.nlm.nih.gov/ec19bcbb4f60b0323e2c6da63af58b95b517033d.fcgi", 
                caption="Coenzyme A Structure", use_container_width=True)
    
    with col2:
        st.markdown("""
<div class="molecule-card">
<h4 style="color: #4fd1c5;">The Biochemical Logic of Vitamins</h4>
<p class="content-text">
Vitamins function as precursors to catalytic coenzymes that enable chemical 
transformations impossible with protein amino acids alone. They provide the 
reactive centers for redox reactions, group transfers, and carbon-carbon bond formations.
</p>

<h5 style="color: #f472b6; margin-top: 1rem;">Key Coenzyme Mechanisms:</h5>

<div class="pathway-step">
<span class="enzyme-name">Thiamine Pyrophosphate (TPP)</span><br>
<small>Decarboxylation via ylide formation (C2 carbanion)</small><br>
<span class="cofactor">Found in: Pyruvate dehydrogenase, transketolase</span>
</div>

<div class="pathway-step">
<span class="enzyme-name">NAD⁺/NADP⁺</span><br>
<small>Hydride transfer to C4 of nicotinamide ring</small><br>
<span class="cofactor">Pro-R specificity | 2-electron transfer</span>
</div>

<div class="pathway-step">
<span class="enzyme-name">FAD/FMN</span><br>
<small>Isoalloxazine ring system | 2e⁻/1e⁻ transfers</small><br>
<span class="cofactor">Semiquinone radical intermediate</span>
</div>

<div class="pathway-step">
<span class="enzyme-name">Coenzyme A</span><br>
<small>Acyl group carrier via thioester linkage</small><br>
<span class="cofactor">High-energy bond (ΔG°' ~ -31.4 kJ/mol)</span>
</div>

<div class="pathway-step">
<span class="enzyme-name">Pyridoxal Phosphate (PLP)</span><br>
<small>Schiff base formation | Electron sink stabilization</small><br>
<span class="cofactor">Transamination, decarboxylation, racemization</span>
</div>
</div>
""", unsafe_allow_html=True)
    
    # Vitamin Table
    vitamin_data = {
        "Vitamin": ["B1 (Thiamine)", "B2 (Riboflavin)", "B3 (Niacin)", "B5 (Pantothenic)", "B6 (Pyridoxine)", "B7 (Biotin)", "B9 (Folate)", "B12 (Cobalamin)", "C (Ascorbic)"],
        "Coenzyme": ["TPP", "FMN/FAD", "NAD⁺/NADP⁺", "CoA", "PLP", "Biotin-lysine", "THF", "Methyl/Adenosyl-Cbl", "Ascorbate"],
        "Key Reaction": ["Decarboxylation", "Redox (2e⁻/1e⁻)", "Hydride transfer", "Acyl transfer", "Transamination", "Carboxylation", "1-Carbon transfer", "Methyl transfer", "Hydroxylation"],
        "Metal Required": ["Mg²⁺", "None", "None", "None", "None", "None", "None", "Co³⁺", "Fe²⁺/Cu⁺"]
    }
    
    df_vit = pd.DataFrame(vitamin_data)
    st.dataframe(df_vit, use_container_width=True, hide_index=True)
    
    # Video Section
    st.markdown("---")
    st.markdown('<h3 style="color: #4fd1c5; font-family: Orbitron;">📺 Vitamin Biochemistry Videos</h3>', unsafe_allow_html=True)
    
    vid_col1, vid_col2 = st.columns(2)
    with vid_col1:
        st.markdown("""
<div class="video-container">
<iframe width="100%" height="100%" src="https://www.youtube.com/embed/7IaYSxDp88s" 
frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; 
gyroscope; picture-in-picture" allowfullscreen></iframe>
</div>
<p style="text-align: center; color: #a0aec0;">Coenzymes and Vitamins Explained</p>
""", unsafe_allow_html=True)
    
    with vid_col2:
        st.markdown("""
<div class="video-container">
<iframe width="100%" height="100%" src="https://www.youtube.com/embed/9iTKlw3Ee8o" 
frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; 
gyroscope; picture-in-picture" allowfullscreen></iframe>
</div>
<p style="text-align: center; color: #a0aec0;">Amino Acid Metabolism</p>
""", unsafe_allow_html=True)

# Tab 3: Gut Microbiome
with tabs[2]:
    st.markdown('<h2 class="section-title">The Gut Microbiome: Your Forgotten Organ</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image("https://kimi-web-img.moonshot.cn/img/c8.alamy.com/61bab6c1e18285a1a7a8b5258518fb3cb138e8fe.jpg", 
                caption="Gut Bacteria Microbiome 3D Illustration", use_container_width=True)
    
    with col2:
        st.markdown("""
<div class="highlight-box">
<h4 style="color: #4fd1c5;">The Microbial Universe Within</h4>
<p class="content-text">
Your gut harbors approximately <strong>10¹⁴ microorganisms</strong> encoding 150-fold 
more genes than your human genome. These bacteria transform indigestible dietary fiber 
into signaling molecules that regulate metabolism, immunity, and even brain function.
</p>
</div>

<div class="metric-card">
<h2 style="color: #ec4899; margin: 0;">~100 trillion</h2>
<p style="color: #a0aec0; margin: 0;">Microbial cells in human gut</p>
</div>
""", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # SCFA Production
    st.markdown('<h3 class="subsection-title">Short-Chain Fatty Acid (SCFA) Production</h3>', unsafe_allow_html=True)
    
    scfa_col1, scfa_col2, scfa_col3 = st.columns(3)
    
    with scfa_col1:
        st.markdown("""
<div class="molecule-card" style="border-color: rgba(251, 191, 36, 0.5);">
<h4 style="color: #fbbf24;">Acetate (C2)</h4>
<div class="chemical-formula">CH₃COO⁻</div>
<p class="content-text" style="font-size: 0.9rem;">
<strong>Producers:</strong> <em>Bacteroides</em> (major phylum)<br>
<strong>Pathway:</strong> Acetyl-CoA or Wood-Ljungdahl<br>
<strong>Host Use:</strong> 50% used by colonocytes; remainder → liver for lipogenesis/cholesterol synthesis
</p>
</div>
""", unsafe_allow_html=True)
    
    with scfa_col2:
        st.markdown("""
<div class="molecule-card" style="border-color: rgba(79, 209, 197, 0.5);">
<h4 style="color: #4fd1c5;">Propionate (C3)</h4>
<div class="chemical-formula">CH₃CH₂COO⁻</div>
<p class="content-text" style="font-size: 0.9rem;">
<strong>Producers:</strong> <em>Bacteroides</em>, <em>Ruminococcus</em><br>
<strong>Pathway:</strong> Succinate or Acrylate<br>
<strong>Host Use:</strong> → Succinyl-CoA (requires B12) → TCA cycle → gluconeogenic precursor
</p>
</div>
""", unsafe_allow_html=True)
    
    with scfa_col3:
        st.markdown("""
<div class="molecule-card" style="border-color: rgba(236, 72, 153, 0.5);">
<h4 style="color: #ec4899;">Butyrate (C4)</h4>
<div class="chemical-formula">CH₃(CH₂)₂COO⁻</div>
<p class="content-text" style="font-size: 0.9rem;">
<strong>Producers:</strong> <em>Faecalibacterium prausnitzii</em>, <em>Roseburia</em><br>
<strong>Pathway:</strong> Butyryl-CoA:acetate CoA-transferase<br>
<strong>Host Use:</strong> Primary colonocyte fuel (60-70%); HDAC inhibitor → epigenetic regulation
</p>
</div>
""", unsafe_allow_html=True)
    
    # Metabolic Cross-Feeding
    st.markdown('<h3 class="subsection-title">Metabolic Cross-Feeding Networks</h3>', unsafe_allow_html=True)
    
    st.markdown("""
<div class="highlight-box">
<p class="content-text">
<strong>Cross-Feeding Example:</strong> <em>Bacteroides</em> produces acetate → utilized by 
<em>Faecalibacterium</em> to produce butyrate. <em>Ruminococcus bromii</em> degrades resistant starch 
→ releases maltodextrins for <em>Bacteroides</em> and butyrate producers. This syntrophic relationships 
maximize energy extraction from dietary fiber.
</p>
</div>
""", unsafe_allow_html=True)
    
    # Video Section
    st.markdown("---")
    st.markdown('<h3 style="color: #4fd1c5; font-family: Orbitron;">📺 Gut Microbiome Videos</h3>', unsafe_allow_html=True)
    
    vid_col1, vid_col2 = st.columns(2)
    with vid_col1:
        st.markdown("""
<div class="video-container">
<iframe width="100%" height="100%" src="https://www.youtube.com/embed/0kKNwS_j_1E" 
frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; 
gyroscope; picture-in-picture" allowfullscreen></iframe>
</div>
<p style="text-align: center; color: #a0aec0;">The Gut Microbiome Explained</p>
""", unsafe_allow_html=True)
    
    with vid_col2:
        st.markdown("""
<div class="video-container">
<iframe width="100%" height="100%" src="https://www.youtube.com/embed/YB-8JEo_0bI" 
frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; 
gyroscope; picture-in-picture" allowfullscreen></iframe>
</div>
<p style="text-align: center; color: #a0aec0;">How Microbes Influence Metabolism</p>
""", unsafe_allow_html=True)

# Tab 4: DNA & Repair
with tabs[3]:
    st.markdown('<h2 class="section-title">DNA Maintenance: The Molecular Repair Shop</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image("https://kimi-web-img.moonshot.cn/img/microbenotes.com/1e3a5ef725a9d417c35dcf130c943547731e0bde.jpeg", 
                caption="DNA Repair Mechanisms Overview", use_container_width=True)
    
    with col2:
        st.markdown("""
<div class="molecule-card">
<h4 style="color: #f472b6;">Why DNA Repair Requires Food</h4>
<p class="content-text">
Every cellular process—from DNA replication to repair—requires energy and specific nutrients. 
DNA repair mechanisms consume ATP, require metal cofactors (Zn²⁺, Mg²⁺), and depend on 
nucleotide precursors synthesized from dietary components.
</p>

<h5 style="color: #4fd1c5; margin-top: 1rem;">Nutrient Requirements:</h5>
<ul style="color: #e2e8f0;">
<li><strong>ATP</strong> - For helicases, kinases, ligases</li>
<li><strong>Zinc</strong> - DNA glycosylases (BER)</li>
<li><strong>Magnesium</strong> - Polymerases, endonucleases</li>
<li><strong>B-vitamins</strong> - Nucleotide synthesis (B9, B12)</li>
<li><strong>Antioxidants</strong> - Prevent oxidative DNA damage</li>
</ul>
</div>
""", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # DNA Repair Mechanisms
    st.markdown('<h3 class="subsection-title">Major DNA Repair Pathways</h3>', unsafe_allow_html=True)
    
    repair_col1, repair_col2, repair_col3 = st.columns(3)
    
    with repair_col1:
        st.markdown("""
<div class="molecule-card">
<h4 style="color: #fbbf24;">Base Excision Repair (BER)</h4>
<p class="content-text" style="font-size: 0.9rem;">
<strong>Targets:</strong> Damaged bases (oxidized, deaminated)<br>
<strong>Mechanism:</strong><br>
1. DNA glycosylase recognizes damage<br>
2. Cleaves N-glycosidic bond<br>
3. AP endonuclease cleaves backbone<br>
4. DNA polymerase β inserts correct base<br>
5. DNA ligase III seals nick<br>
<br>
<span class="cofactor">Requires: Zn²⁺, Mg²⁺, ATP</span>
</p>
</div>
""", unsafe_allow_html=True)
    
    with repair_col2:
        st.markdown("""
<div class="molecule-card">
<h4 style="color: #4fd1c5;">Nucleotide Excision Repair (NER)</h4>
<p class="content-text" style="font-size: 0.9rem;">
<strong>Targets:</strong> Bulky lesions (dimers, adducts)<br>
<strong>Mechanism:</strong><br>
1. XPC-RAD23B recognizes damage<br>
2. TFIIH helicases (XPB, XPD) unwind<br>
3. XPA-RPA verify damage<br>
4. XPG and ERCC1-XPF cleave<br>
5. DNA polymerase δ/ε fills gap<br>
6. DNA ligase I seals<br>
<br>
<span class="cofactor">Requires: ATP, Mg²⁺</span>
</p>
</div>
""", unsafe_allow_html=True)
    
    with repair_col3:
        st.markdown("""
<div class="molecule-card">
<h4 style="color: #ec4899;">Homologous Recombination</h4>
<p class="content-text" style="font-size: 0.9rem;">
<strong>Targets:</strong> Double-strand breaks<br>
<strong>Mechanism:</strong><br>
1. MRN complex detects break<br>
2. ATM kinase activation<br>
3. CtIP/BRCA1-mediated resection<br>
4. RPA binds ssDNA<br>
5. RAD51 nucleofilament formation<br>
6. Strand invasion & resolution<br>
<br>
<span class="cofactor">Requires: ATP, Mg²⁺, Mn²⁺</span>
</p>
</div>
""", unsafe_allow_html=True)
    
    # Autophagy Section
    st.markdown('<h3 class="subsection-title">Autophagy: Cellular Recycling</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image("https://kimi-web-img.moonshot.cn/img/media.springernature.com/9f622edc9a436b9b1813c449da55fcf9861e479f.png", 
                caption="Autophagy Mechanisms", use_container_width=True)
    
    with col2:
        st.markdown("""
<div class="molecule-card">
<h4 style="color: #4fd1c5;">Macroautophagy Process</h4>
<p class="content-text">
Nutrient deprivation triggers autophagy, recycling cellular components for energy 
and building blocks. This process requires significant ATP for ubiquitination-like 
reactions and GTP for Rab proteins.
</p>

<div class="pathway-step">
<span class="enzyme-name">Initiation</span><br>
<small>mTORC1 inhibition → ULK1 complex activation</small>
</div>

<div class="pathway-step">
<span class="enzyme-name">Nucleation</span><br>
<small>PI3K-III complex generates PI3P membrane</small>
</div>

<div class="pathway-step">
<span class="enzyme-name">Elongation</span><br>
<small>ATG5-ATG12-ATG16L1 complex + LC3 lipidation</small>
</div>

<div class="pathway-step">
<span class="enzyme-name">Fusion</span><br>
<small>Autophagosome + Lysosome (Rab7, SNAREs) → Degradation</small>
</div>
</div>
""", unsafe_allow_html=True)
    
    # Video Section
    st.markdown("---")
    st.markdown('<h3 style="color: #4fd1c5; font-family: Orbitron;">📺 DNA Repair & Autophagy Videos</h3>', unsafe_allow_html=True)
    
    vid_col1, vid_col2 = st.columns(2)
    with vid_col1:
        st.markdown("""
<div class="video-container">
<iframe width="100%" height="100%" src="https://www.youtube.com/embed/6zLmW5k3_0o" 
frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; 
gyroscope; picture-in-picture" allowfullscreen></iframe>
</div>
<p style="text-align: center; color: #a0aec0;">DNA Repair Mechanisms Animation</p>
""", unsafe_allow_html=True)
    
    with vid_col2:
        st.markdown("""
<div class="video-container">
<iframe width="100%" height="100%" src="https://www.youtube.com/embed/6_bC4wqQ3_8" 
frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; 
gyroscope; picture-in-picture" allowfullscreen></iframe>
</div>
<p style="text-align: center; color: #a0aec0;">Autophagy Explained</p>
""", unsafe_allow_html=True)

# Tab 5: Neurochemistry
with tabs[4]:
    st.markdown('<h2 class="section-title">Neurotransmitter Synthesis: Brain Chemistry</h2>', unsafe_allow_html=True)
    
    st.markdown("""
<div class="highlight-box">
<p class="content-text">
The brain consumes <strong>20% of the body's energy</strong> while comprising only 2% of body weight. 
Neurotransmitter synthesis depends entirely on dietary precursors—amino acids from protein 
intake—and requires vitamin-derived cofactors for every synthetic step.
</p>
</div>
""", unsafe_allow_html=True)
    
    # Neurotransmitter Pathways
    neuro_col1, neuro_col2, neuro_col3 = st.columns(3)
    
    with neuro_col1:
        st.markdown("""
<div class="molecule-card">
<h4 style="color: #fbbf24;">Serotonin (5-HT)</h4>
<div class="chemical-formula">C₁₀H₁₂N₂O</div>
<p class="content-text" style="font-size: 0.9rem;">
<strong>Precursor:</strong> Tryptophan (essential amino acid)<br>
<strong>Step 1:</strong> Tryptophan hydroxylase<br>
<span class="cofactor">Requires: Fe²⁺, Tetrahydrobiopterin</span><br>
<strong>Step 2:</strong> Aromatic L-amino acid decarboxylase<br>
<span class="cofactor">Requires: PLP (Vitamin B6)</span><br>
<br>
<strong>Function:</strong> Mood regulation, sleep, appetite
</p>
</div>
""", unsafe_allow_html=True)
    
    with neuro_col2:
        st.markdown("""
<div class="molecule-card">
<h4 style="color: #4fd1c5;">Dopamine</h4>
<div class="chemical-formula">C₈H₁₁NO₂</div>
<p class="content-text" style="font-size: 0.9rem;">
<strong>Precursor:</strong> Tyrosine (from Phenylalanine)<br>
<strong>Step 1:</strong> Tyrosine hydroxylase<br>
<span class="cofactor">Requires: Fe²⁺, Tetrahydrobiopterin</span><br>
<strong>Step 2:</strong> AADC (PLP-dependent)<br>
<strong>Step 3:</strong> Dopamine β-hydroxylase<br>
<span class="cofactor">Requires: Cu²⁺, Vitamin C</span><br>
<br>
<strong>Function:</strong> Reward, motivation, motor control
</p>
</div>
""", unsafe_allow_html=True)
    
    with neuro_col3:
        st.markdown("""
<div class="molecule-card">
<h4 style="color: #ec4899;">Acetylcholine</h4>
<div class="chemical-formula">C₇H₁₆NO₂⁺</div>
<p class="content-text" style="font-size: 0.9rem;">
<strong>Precursors:</strong> Choline + Acetyl-CoA<br>
<strong>Synthesis:</strong> Choline acetyltransferase (ChAT)<br>
<strong>Storage:</strong> Vesicular acetylcholine transporter (VAChT)<br>
<strong>Release:</strong> Calcium-dependent exocytosis<br>
<strong>Breakdown:</strong> Acetylcholinesterase<br>
<span class="cofactor">Serine hydrolase mechanism</span><br>
<br>
<strong>Function:</strong> Learning, memory, muscle contraction
</p>
</div>
""", unsafe_allow_html=True)
    
    # Brain Energy Stats
    st.markdown("---")
    st.markdown('<h3 class="subsection-title">Brain Energy Metabolism</h3>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Brain Weight", "2% of body", "But 20% energy use")
    with col2:
        st.metric("Daily Glucose Use", "120g", "Primarily for ATP")
    with col3:
        st.metric("Ketone Utilization", "60-70% during fasting", "Alternative fuel")
    with col4:
        st.metric("Blood Flow", "15% of cardiac output", "Continuous supply needed")
    
    # Video Section
    st.markdown("---")
    st.markdown('<h3 style="color: #4fd1c5; font-family: Orbitron;">📺 Neurochemistry Videos</h3>', unsafe_allow_html=True)
    
    vid_col1, vid_col2 = st.columns(2)
    with vid_col1:
        st.markdown("""
<div class="video-container">
<iframe width="100%" height="100%" src="https://www.youtube.com/embed/6Ngs5WYR2fE" 
frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; 
gyroscope; picture-in-picture" allowfullscreen></iframe>
</div>
<p style="text-align: center; color: #a0aec0;">Neurotransmitter Synthesis</p>
""", unsafe_allow_html=True)
    
    with vid_col2:
        st.markdown("""
<div class="video-container">
<iframe width="100%" height="100%" src="https://www.youtube.com/embed/WfPDE8VyVj8" 
frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; 
gyroscope; picture-in-picture" allowfullscreen></iframe>
</div>
<p style="text-align: center; color: #a0aec0;">Brain Energy Metabolism</p>
""", unsafe_allow_html=True)

# Tab 6: Starvation Physiology
with tabs[5]:
    st.markdown('<h2 class="section-title">Starvation Physiology: Metabolic Adaptations</h2>', unsafe_allow_html=True)
    
    st.markdown("""
<div class="highlight-box" style="border-color: rgba(239, 68, 68, 0.5); background: rgba(239, 68, 68, 0.05);">
<p class="content-text">
When food intake ceases, the body orchestrates a remarkable series of metabolic adaptations 
to preserve vital functions. Understanding these pathways highlights the critical importance 
of continuous nutrient supply.
</p>
</div>
""", unsafe_allow_html=True)
    
    # Timeline
    st.markdown('<h3 class="subsection-title">Metabolic Timeline of Starvation</h3>', unsafe_allow_html=True)
    
    timeline_data = [
        {"Time": "0-6 hours", "Phase": "Post-absorptive", "Key Changes": "Glycogenolysis maintains glucose; Lipolysis activated via HSL"},
        {"Time": "6-24 hours", "Phase": "Early fasting", "Key Changes": "Gluconeogenesis activated (liver, kidney); Alanine cycle active"},
        {"Time": "24h-2 weeks", "Phase": "Ketogenic adaptation", "Key Changes": "Ketogenesis dominant; Brain ketone use increases to 60-70%"},
        {"Time": "2+ weeks", "Phase": "Protein sparing", "Key Changes": "Fat-derived energy dominant; Vital organ protein catabolism"}
    ]
    
    df_timeline = pd.DataFrame(timeline_data)
    st.dataframe(df_timeline, use_container_width=True, hide_index=True)
    
    # Ketone Body Metabolism
    st.markdown('<h3 class="subsection-title">Ketone Body Metabolism</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("""
<div class="molecule-card">
<h4 style="color: #fbbf24;">Ketogenesis (Liver Mitochondria)</h4>
<p class="content-text">
When oxaloacetate is depleted for gluconeogenesis, acetyl-CoA accumulates 
and is diverted to ketone body synthesis.
</p>

<div class="pathway-step">
<span class="enzyme-name">Step 1:</span> 2 Acetyl-CoA → Acetoacetyl-CoA<br>
<small>Thiolase enzyme</small>
</div>

<div class="pathway-step">
<span class="enzyme-name">Step 2:</span> + Acetyl-CoA → HMG-CoA<br>
<small>HMG-CoA synthase (mitochondrial)</small>
</div>

<div class="pathway-step">
<span class="enzyme-name">Step 3:</span> HMG-CoA → Acetoacetate + Acetyl-CoA<br>
<small>HMG-CoA lyase</small>
</div>

<div class="pathway-step">
<span class="enzyme-name">Step 4:</span> Acetoacetate → β-hydroxybutyrate<br>
<small>β-hydroxybutyrate dehydrogenase (NADH-dependent)</small>
</div>

<div style="margin-top: 1rem; padding: 1rem; background: rgba(251, 191, 36, 0.1); border-radius: 8px;">
<strong style="color: #fbbf24;">Spontaneous:</strong> Acetoacetate → Acetone (breath odor)
</div>
</div>
""", unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
<div class="molecule-card">
<h4 style="color: #4fd1c5;">Ketone Utilization (Brain, Heart, Muscle)</h4>
<p class="content-text">
Extrahepatic tissues convert ketones back to acetyl-CoA for energy production.
</p>

<div class="pathway-step">
<span class="enzyme-name">Step 1:</span> β-hydroxybutyrate → Acetoacetate<br>
<small>β-hydroxybutyrate dehydrogenase (NAD⁺-dependent)</small>
</div>

<div class="pathway-step">
<span class="enzyme-name">Step 2:</span> Acetoacetate + Succinyl-CoA → Acetoacetyl-CoA<br>
<small>3-ketoacid CoA-transferase (succinyl-CoA as CoA donor)</small>
</div>

<div class="pathway-step">
<span class="enzyme-name">Step 3:</span> Acetoacetyl-CoA → 2 Acetyl-CoA<br>
<small>Thiolase</small>
</div>

<div class="pathway-step">
<span class="enzyme-name">Step 4:</span> Acetyl-CoA → TCA cycle → ATP<br>
<small>Complete oxidation</small>
</div>

<div style="margin-top: 1rem; padding: 1rem; background: rgba(79, 209, 197, 0.1); border-radius: 8px;">
<strong style="color: #4fd1c5;">Result:</strong> Brain reduces glucose requirement from 120g/day to ~40g/day
</div>
</div>
""", unsafe_allow_html=True)
    
    # Survival Limits
    st.markdown("---")
    st.markdown('<h3 class="subsection-title">Survival Limits</h3>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Without Water", "3-7 days", "Dehydration fatal")
    with col2:
        st.metric("Without Food", "8-12 weeks", "Depends on adiposity")
    with col3:
        st.metric("Protein Loss Fatal", "30-50% body mass", "Organ failure")
    
    # Video Section
    st.markdown("---")
    st.markdown('<h3 style="color: #4fd1c5; font-family: Orbitron;">📺 Metabolic Adaptation Videos</h3>', unsafe_allow_html=True)
    
    vid_col1, vid_col2 = st.columns(2)
    with vid_col1:
        st.markdown("""
<div class="video-container">
<iframe width="100%" height="100%" src="https://www.youtube.com/embed/fR3jx4p3Fds" 
frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; 
gyroscope; picture-in-picture" allowfullscreen></iframe>
</div>
<p style="text-align: center; color: #a0aec0;">Metabolic Adaptations to Fasting</p>
""", unsafe_allow_html=True)
    
    with vid_col2:
        st.markdown("""
<div class="video-container">
<iframe width="100%" height="100%" src="https://www.youtube.com/embed/fR3jx4p3Fds" 
frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; 
gyroscope; picture-in-picture" allowfullscreen></iframe>
</div>
<p style="text-align: center; color: #a0aec0;">Ketosis and Brain Fuel</p>
""", unsafe_allow_html=True)

# Tab 7: Interactive Lab
with tabs[6]:
    st.markdown('<h2 class="section-title">🔬 Interactive Molecular Lab</h2>', unsafe_allow_html=True)
    
    st.markdown("""
<div class="highlight-box">
<p class="content-text">
Explore biochemical calculations and interactive visualizations to understand 
the quantitative aspects of human nutrition and metabolism.
</p>
</div>
""", unsafe_allow_html=True)
    
    # ATP Calculator
    st.markdown('<h3 class="subsection-title">ATP Yield Calculator</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Input Substrates")
        glucose_mmol = st.number_input("Glucose (mmol)", min_value=0.0, max_value=100.0, value=1.0, step=0.1)
        fatty_acid_c16 = st.number_input("Palmitate C16:0 (mmol)", min_value=0.0, max_value=10.0, value=0.0, step=0.1)
        
        st.markdown("### Conditions")
        aerobic = st.toggle("Aerobic Conditions", value=True)
        if not aerobic:
            st.warning("Anaerobic conditions: Only glycolysis operates. Net ATP = 2 per glucose.")
    
    with col2:
        st.markdown("### Calculated ATP Yield")
        
        if aerobic:
            # Glycolysis: 2 ATP + 2 NADH
            # Pyruvate dehydrogenase: 2 NADH
            # TCA cycle: 6 NADH + 2 FADH2 + 2 GTP
            # Oxidative phosphorylation: ~2.5 per NADH, ~1.5 per FADH2
            
            atp_from_glucose = glucose_mmol * (2 + (2*2.5) + (2*2.5) + (6*2.5) + (2*1.5) + 2)
            
            # Palmitate (C16): 8 acetyl-CoA, 7 FADH2, 7 NADH from beta-oxidation
            # Plus TCA cycle for each acetyl-CoA
            if fatty_acid_c16 > 0:
                activation_cost = 2  # ATP → AMP + PPi (equivalent to 2 ATP)
                beta_oxidation_atp = (7 * 1.5) + (7 * 2.5)  # FADH2 and NADH
                tca_atp_per_acetyl = (3 * 2.5) + (1 * 1.5) + 1  # NADH, FADH2, GTP
                atp_from_fatty_acid = fatty_acid_c16 * (-activation_cost + beta_oxidation_atp + (8 * tca_atp_per_acetyl))
            else:
                atp_from_fatty_acid = 0
            
            total_atp = atp_from_glucose + atp_from_fatty_acid
            st.metric("Total ATP Yield", f"{total_atp:.1f} mmol", "Equivalent to ~30.5 kJ/mmol")
            st.metric("From Glucose", f"{atp_from_glucose:.1f} mmol", f"Efficiency: ~40%")
            if fatty_acid_c16 > 0:
                st.metric("From Palmitate", f"{atp_from_fatty_acid:.1f} mmol", f"Efficiency: ~60%")
        else:
            # Anaerobic: only 2 ATP per glucose
            total_atp = glucose_mmol * 2
            st.metric("Total ATP Yield", f"{total_atp:.1f} mmol", "Anaerobic - Low efficiency")
            st.info("Under anaerobic conditions, pyruvate is converted to lactate to regenerate NAD⁺")
    
    # Molecular Structure Viewer
    st.markdown("---")
    st.markdown('<h3 class="subsection-title">3D Molecular Structure Explorer</h3>', unsafe_allow_html=True)
    
    molecule = st.selectbox(
        "Select Molecule to Explore",
        ["ATP (Adenosine Triphosphate)", "Glucose", "Coenzyme A", "NAD⁺", "Heme Group", "Cholesterol"]
    )
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown(f"""
        <div class="molecule-card">
            <h4 style="color: #4fd1c5;">{molecule}</h4>
        """, unsafe_allow_html=True)
        
        if molecule == "ATP (Adenosine Triphosphate)":
            st.markdown("""
<div class="chemical-formula">C₁₀H₁₆N₅O₁₃P₃</div>
<p class="content-text" style="font-size: 0.9rem;">
<strong>Structure:</strong> Adenine + Ribose + 3 Phosphate groups<br>
<strong>High-energy bonds:</strong> 2 phosphoanhydride bonds (~30.5 kJ/mol each)<br>
<strong>Function:</strong> Universal energy currency<br>
<strong>Synthesis:</strong> Oxidative phosphorylation, substrate-level phosphorylation
</p>
""", unsafe_allow_html=True)
        elif molecule == "Glucose":
            st.markdown("""
<div class="chemical-formula">C₆H₁₂O₆</div>
<p class="content-text" style="font-size: 0.9rem;">
<strong>Structure:</strong> 6-carbon aldohexose<br>
<strong>Ring form:</strong> Pyranose (6-membered) or Furanose (5-membered)<br>
<strong>Isomers:</strong> α-D-glucose and β-D-glucose<br>
<strong>Function:</strong> Primary energy source for brain and red blood cells
</p>
""", unsafe_allow_html=True)
        elif molecule == "Coenzyme A":
            st.markdown("""
<div class="chemical-formula">C₂₁H₃₆N₇O₁₆P₃S</div>
<p class="content-text" style="font-size: 0.9rem;">
<strong>Structure:</strong> Pantothenate + Cysteamine + ADP-3'-phosphate<br>
<strong>Active group:</strong> Thiol (-SH) terminal cysteamine<br>
<strong>Function:</strong> Acyl group carrier in metabolism<br>
<strong>High-energy thioester:</strong> Acetyl-CoA, Succinyl-CoA
</p>
""", unsafe_allow_html=True)
        elif molecule == "NAD⁺":
            st.markdown("""
<div class="chemical-formula">C₂₁H₂₇N₇O₁₄P₂⁺</div>
<p class="content-text" style="font-size: 0.9rem;">
<strong>Structure:</strong> Nicotinamide + Ribose + Phosphate + ADP<br>
<strong>Redox center:</strong> Nicotinamide ring (C4)<br>
<strong>Function:</strong> Electron carrier (oxidizing agent)<br>
<strong>Vitamin source:</strong> Niacin (Vitamin B3)
</p>
""", unsafe_allow_html=True)
        elif molecule == "Heme Group":
            st.markdown("""
<div class="chemical-formula">C₃₄H₃₂N₄O₄Fe</div>
<p class="content-text" style="font-size: 0.9rem;">
<strong>Structure:</strong> Protoporphyrin IX ring + Fe²⁺<br>
<strong>Coordination:</strong> 4 pyrrole nitrogens + 2 axial ligands<br>
<strong>Function:</strong> Oxygen binding (hemoglobin), electron transfer (cytochromes)<br>
<strong>Iron source:</strong> Dietary heme/non-heme iron
</p>
""", unsafe_allow_html=True)
        elif molecule == "Cholesterol":
            st.markdown("""
<div class="chemical-formula">C₂₇H₄₆O</div>
<p class="content-text" style="font-size: 0.9rem;">
<strong>Structure:</strong> Steroid nucleus (4 fused rings) + 8-carbon side chain<br>
<strong>Polar group:</strong> 3β-hydroxyl group (amphipathic)<br>
<strong>Function:</strong> Membrane fluidity, steroid hormone precursor, bile acids<br>
<strong>Synthesis:</strong> 19-step pathway from acetyl-CoA
</p>
""", unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        # Interactive visualization using Plotly
        import plotly.graph_objects as go
        import plotly.express as px
        
        if molecule == "ATP (Adenosine Triphosphate)":
            # Create ATP structure visualization
            fig = go.Figure()
            
            # Adenine ring atoms (simplified 2D representation)
            adenine_x = [0, 1, 1.5, 1, 0, -0.5, -0.5]
            adenine_y = [2, 2, 1, 0, 0, 1, 1.5]
            
            fig.add_trace(go.Scatter(
                x=adenine_x, y=adenine_y,
                mode='lines+markers',
                name='Adenine',
                line=dict(color='#ec4899', width=3),
                marker=dict(size=15, color='#ec4899')
            ))
            
            # Ribose
            ribose_x = [0, -0.5, -1, -0.5, 0]
            ribose_y = [0, -0.5, -1, -1.5, -1]
            
            fig.add_trace(go.Scatter(
                x=ribose_x, y=ribose_y,
                mode='lines+markers',
                name='Ribose',
                line=dict(color='#4fd1c5', width=3),
                marker=dict(size=12, color='#4fd1c5')
            ))
            
            # Phosphate chain
            phosphate_x = [-0.5, -1.5, -2.5, -3.5]
            phosphate_y = [-1.5, -2, -2.5, -3]
            
            fig.add_trace(go.Scatter(
                x=phosphate_x, y=phosphate_y,
                mode='lines+markers+text',
                name='Phosphate Chain',
                line=dict(color='#fbbf24', width=4),
                marker=dict(size=20, color='#fbbf24', symbol='diamond'),
                text=['α', 'β', 'γ', ''],
                textposition="top center"
            ))
            
            # High energy bonds
            fig.add_annotation(x=-1, y=-2.25, text="High-energy<br>phosphoanhydride<br>bond", 
                             showarrow=True, arrowhead=2, ax=40, ay=-40,
                             font=dict(color='#fbbf24', size=10))
            
            fig.update_layout(
                title=dict(text='ATP Molecular Structure (Schematic)', font=dict(color='white')),
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(26,32,44,0.5)',
                font=dict(color='white'),
                showlegend=True,
                xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                height=400
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
        elif molecule == "Glucose":
            # Glucose ring structure
            fig = go.Figure()
            
            # Hexagon for pyranose ring
            angles = np.linspace(0, 2*np.pi, 7)[:-1]
            ring_x = np.cos(angles) * 1.5
            ring_y = np.sin(angles) * 1.5
            
            fig.add_trace(go.Scatter(
                x=np.append(ring_x, ring_x[0]), 
                y=np.append(ring_y, ring_y[0]),
                mode='lines+markers',
                name='Pyranose Ring',
                line=dict(color='#4fd1c5', width=3),
                marker=dict(size=12, color='#4fd1c5')
            ))
            
            # Carbon positions
            fig.add_trace(go.Scatter(
                x=ring_x, y=ring_y,
                mode='markers+text',
                name='Carbons',
                marker=dict(size=20, color='#667eea'),
                text=['C1', 'C2', 'C3', 'C4', 'C5', 'C6'],
                textposition="top center",
                textfont=dict(color='white', size=10)
            ))
            
            # OH groups
            oh_x = ring_x * 1.8
            oh_y = ring_y * 1.8
            fig.add_trace(go.Scatter(
                x=oh_x, y=oh_y,
                mode='markers',
                name='OH Groups',
                marker=dict(size=10, color='#f472b6', symbol='circle-open')
            ))
            
            fig.update_layout(
                title=dict(text='α-D-Glucose Pyranose Ring', font=dict(color='white')),
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(26,32,44,0.5)',
                font=dict(color='white'),
                showlegend=True,
                xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, scaleanchor="x", scaleratio=1),
                height=400
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
        else:
            # Generic molecular visualization for other molecules
            fig = go.Figure()
            
            # Create a spiral representation of molecular complexity
            t = np.linspace(0, 4*np.pi, 100)
            x = np.cos(t) * (1 + 0.2*t)
            y = np.sin(t) * (1 + 0.2*t)
            z = np.linspace(0, 5, 100)
            
            fig.add_trace(go.Scatter3d(
                x=x, y=y, z=z,
                mode='lines',
                line=dict(color='#4fd1c5', width=4),
                name='Carbon Backbone'
            ))
            
            # Add functional groups as spheres
            fig.add_trace(go.Scatter3d(
                x=[x[20], x[50], x[80]], 
                y=[y[20], y[50], y[80]], 
                z=[z[20], z[50], z[80]],
                mode='markers',
                marker=dict(size=10, color=['#ec4899', '#fbbf24', '#667eea']),
                name='Functional Groups'
            ))
            
            fig.update_layout(
                title=dict(text=f'{molecule} 3D Structure (Representative)', font=dict(color='white')),
                paper_bgcolor='rgba(0,0,0,0)',
                scene=dict(
                    xaxis=dict(backgroundcolor='rgba(26,32,44,0.5)', gridcolor='gray', showbackground=True),
                    yaxis=dict(backgroundcolor='rgba(26,32,44,0.5)', gridcolor='gray', showbackground=True),
                    zaxis=dict(backgroundcolor='rgba(26,32,44,0.5)', gridcolor='gray', showbackground=True),
                    aspectmode='cube'
                ),
                font=dict(color='white'),
                height=500
            )
            
            st.plotly_chart(fig, use_container_width=True)
    
    # Metabolic Pathway Simulator
    st.markdown("---")
    st.markdown('<h3 class="subsection-title">Metabolic Pathway Simulator</h3>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        pathway = st.selectbox(
            "Select Pathway",
            ["Glycolysis", "Citric Acid Cycle", "Beta-Oxidation", "Ketogenesis"]
        )
    
    with col2:
        substrate_conc = st.slider("Substrate Concentration (mM)", 0.1, 10.0, 1.0, 0.1)
    
    with col3:
        enzyme_activity = st.slider("Enzyme Activity (%)", 10, 100, 100, 5)
    
    # Simulate pathway flux
    time_points = np.linspace(0, 10, 100)
    
    if pathway == "Glycolysis":
        # Michaelis-Menten kinetics simulation
        vmax = enzyme_activity / 100 * 5  # arbitrary units
        km = 0.5
        flux = (vmax * substrate_conc) / (km + substrate_conc) * (1 - np.exp(-time_points))
        product = flux * time_points
        intermediate = substrate_conc * np.exp(-time_points/2)
        
    elif pathway == "Citric Acid Cycle":
        # Cyclic pathway with oscillations
        flux = enzyme_activity / 100 * 3 * np.ones_like(time_points)
        product = np.cumsum(flux) * 0.1
        intermediate = substrate_conc * (1 + 0.3 * np.sin(time_points))
        
    elif pathway == "Beta-Oxidation":
        # Linear processing of fatty acids
        cycles = 4  # for C16 fatty acid
        flux = enzyme_activity / 100 * 2 * np.ones_like(time_points)
        product = flux * time_points * cycles
        intermediate = substrate_conc * np.exp(-time_points/3)
        
    else:  # Ketogenesis
        # Inducible pathway
        induction = 1 - np.exp(-time_points/3)
        flux = enzyme_activity / 100 * 1.5 * induction
        product = np.cumsum(flux) * 0.2
        intermediate = substrate_conc * (1 - induction * 0.5)
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=time_points, y=intermediate,
        mode='lines',
        name='Substrate',
        line=dict(color='#4fd1c5', width=3)
    ))
    
    fig.add_trace(go.Scatter(
        x=time_points, y=flux,
        mode='lines',
        name='Pathway Flux',
        line=dict(color='#fbbf24', width=3, dash='dash')
    ))
    
    fig.add_trace(go.Scatter(
        x=time_points, y=product,
        mode='lines',
        name='Product Accumulation',
        line=dict(color='#ec4899', width=3)
    ))
    
    fig.update_layout(
        title=dict(text=f'{pathway} Kinetic Simulation', font=dict(color='white')),
        xaxis=dict(title='Time (arbitrary units)', gridcolor='gray', color='white'),
        yaxis=dict(title='Concentration / Flux', gridcolor='gray', color='white'),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(26,32,44,0.5)',
        font=dict(color='white'),
        legend=dict(bgcolor='rgba(0,0,0,0.5)', font=dict(color='white')),
        height=400
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Nutritional Status Calculator
    st.markdown("---")
    st.markdown('<h3 class="subsection-title">Personal Nutritional Requirements Calculator</h3>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        weight = st.number_input("Weight (kg)", min_value=30.0, max_value=200.0, value=70.0, step=0.5)
    
    with col2:
        height = st.number_input("Height (cm)", min_value=100.0, max_value=250.0, value=170.0, step=1.0)
    
    with col3:
        age = st.number_input("Age (years)", min_value=10, max_value=100, value=30, step=1)
    
    with col4:
        activity_level = st.selectbox(
            "Activity Level",
            ["Sedentary", "Light", "Moderate", "Active", "Very Active"]
        )
    
    # Calculate BMR using Mifflin-St Jeor Equation
    bmr = 10 * weight + 6.25 * height - 5 * age + 5  # Male formula
    
    activity_multipliers = {
        "Sedentary": 1.2,
        "Light": 1.375,
        "Moderate": 1.55,
        "Active": 1.725,
        "Very Active": 1.9
    }
    
    tdee = bmr * activity_multipliers[activity_level]
    
    # Macronutrient calculations
    protein_g = weight *     1.6  # 1.6g per kg for active individuals
    fat_g = tdee * 0.25 / 9  # 25% of calories from fat
    carbs_g = (tdee - (protein_g * 4) - (fat_g * 9)) / 4
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Basal Metabolic Rate", f"{bmr:.0f} kcal/day", "Energy at rest")
    with col2:
        st.metric("Total Daily Energy", f"{tdee:.0f} kcal/day", f"Activity: {activity_level}")
    with col3:
        st.metric("Water Requirement", f"{weight * 35:.0f} ml/day", "~35ml per kg")
    
    # Macronutrient breakdown
    st.markdown("### Daily Macronutrient Targets")
    
    macro_col1, macro_col2, macro_col3 = st.columns(3)
    
    with macro_col1:
        st.markdown(f"""
        <div class="molecule-card" style="border-color: #ec4899;">
            <h4 style="color: #ec4899;">Protein</h4>
            <h2>{protein_g:.0f}g</h2>
            <p class="content-text">~{protein_g * 4:.0f} kcal ({(protein_g * 4 / tdee * 100):.0f}%)</p>
            <small>Essential for tissue repair, enzymes, immunity</small>
        </div>
        """, unsafe_allow_html=True)
    
    with macro_col2:
        st.markdown(f"""
        <div class="molecule-card" style="border-color: #fbbf24;">
            <h4 style="color: #fbbf24;">Fats</h4>
            <h2>{fat_g:.0f}g</h2>
            <p class="content-text">~{fat_g * 9:.0f} kcal ({(fat_g * 9 / tdee * 100):.0f}%)</p>
            <small>Hormone synthesis, membrane structure, energy</small>
        </div>
        """, unsafe_allow_html=True)
    
    with macro_col3:
        st.markdown(f"""
        <div class="molecule-card" style="border-color: #4fd1c5;">
            <h4 style="color: #4fd1c5;">Carbohydrates</h4>
            <h2>{carbs_g:.0f}g</h2>
            <p class="content-text">~{carbs_g * 4:.0f} kcal ({(carbs_g * 4 / tdee * 100):.0f}%)</p>
            <small>Primary energy source, brain fuel, fiber</small>
        </div>
        """, unsafe_allow_html=True)
    
    # Micronutrient requirements
    st.markdown("### Essential Micronutrient Requirements")
    
    micro_data = {
        "Nutrient": ["Vitamin C", "Vitamin D", "Vitamin B12", "Iron", "Calcium", "Zinc", "Magnesium", "Omega-3"],
        "Daily Amount": ["90mg", "15μg", "2.4μg", "8-18mg", "1000mg", "11mg", "400mg", "1-2g"],
        "Key Function": ["Collagen synthesis", "Calcium absorption", "Nerve function", "Oxygen transport", "Bone health", "Immunity", "ATP production", "Anti-inflammatory"],
        "Food Sources": ["Citrus, peppers", "Sunlight, fish", "Meat, dairy", "Red meat, spinach", "Dairy, leafy greens", "Oysters, beef", "Nuts, whole grains", "Fatty fish, flax"]
    }
    
    df_micro = pd.DataFrame(micro_data)
    st.dataframe(df_micro, use_container_width=True, hide_index=True)
    
    # Educational Videos Section
    st.markdown("---")
    st.markdown('<h3 style="color: #4fd1c5; font-family: Orbitron;">📚 Comprehensive Educational Video Library</h3>', unsafe_allow_html=True)
    
    video_categories = {
        "Cellular Respiration": [
            ("https://www.youtube.com/embed/QeG7ml-5tW8", "Cellular Respiration Overview"),
            ("https://www.youtube.com/embed/8IlR3jA8zO4", "ATP Synthase Mechanism"),
            ("https://www.youtube.com/embed/00jbG_cfGuQ", "Electron Transport Chain"),
            ("https://www.youtube.com/embed/1DkZwuF4ywI", "Krebs Cycle Detailed")
        ],
        "Metabolism": [
            ("https://www.youtube.com/embed/fR3jx4p3Fds", "Metabolic Adaptations to Fasting"),
            ("https://www.youtube.com/embed/0kKNwS_j_1E", "Ketosis and Ketogenesis"),
            ("https://www.youtube.com/embed/YB-8JEo_0bI", "Fatty Acid Oxidation"),
            ("https://www.youtube.com/embed/l8JHkA8mF3I", "Gluconeogenesis")
        ],
        "Nutrition Science": [
            ("https://www.youtube.com/embed/7IaYSxDp88s", "Vitamins and Coenzymes"),
            ("https://www.youtube.com/embed/9iTKlw3Ee8o", "Amino Acid Metabolism"),
            ("https://www.youtube.com/embed/6_bC4wqQ3_8", "Protein Synthesis"),
            ("https://www.youtube.com/embed/6zLmW5k3_0o", "DNA Repair Mechanisms")
        ],
        "Advanced Topics": [
            ("https://www.youtube.com/embed/WfPDE8VyVj8", "Brain Energy Metabolism"),
            ("https://www.youtube.com/embed/6Ngs5WYR2fE", "Neurotransmitter Synthesis"),
            ("https://www.youtube.com/embed/0kKNwS_j_1E", "Gut Microbiome"),
            ("https://www.youtube.com/embed/6_bC4wqQ3_8", "Autophagy Mechanisms")
        ]
    }
    
    selected_category = st.selectbox("Select Video Category", list(video_categories.keys()))
    
    vid_cols = st.columns(2)
    for idx, (url, title) in enumerate(video_categories[selected_category]):
        with vid_cols[idx % 2]:
            st.markdown(f"""
            <div class="video-container">
                <iframe width="100%" height="100%" src="{url}" 
                frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; 
                gyroscope; picture-in-picture" allowfullscreen></iframe>
            </div>
            <p style="text-align: center; color: #a0aec0; margin-bottom: 2rem;">{title}</p>
            """, unsafe_allow_html=True)
    
    # Footer
    st.markdown("---")
    st.markdown("""
<div style="background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(168, 85, 247, 0.1) 100%); 
padding: 2rem; border-radius: 20px; margin-top: 2rem; text-align: center; border: 1px solid rgba(99, 102, 241, 0.3);">
<h3 style="color: #4fd1c5; font-family: 'Orbitron', sans-serif; margin-bottom: 1rem;">
🧬 BioNourish: The Molecular Science of Food
</h3>
<p class="content-text" style="text-align: center; max-width: 800px; margin: 0 auto;">
Understanding the intricate biochemical processes that transform nutrients into life 
empowers us to make informed decisions about our health and well-being. Every meal 
is an opportunity to fuel the remarkable molecular machinery within.
</p>
<div style="margin-top: 1.5rem;">
<span class="info-badge">Biochemistry</span>
<span class="info-badge">Nutrition</span>
<span class="info-badge">Metabolism</span>
<span class="info-badge">Molecular Biology</span>
<span class="info-badge">Physiology</span>
</div>
<p style="color: #64748b; margin-top: 1.5rem; font-size: 0.9rem;">
Built with Streamlit • Data sources: PubMed, Nature, Khan Academy, RCSB PDB
</p>
</div>
""", unsafe_allow_html=True)

# Sidebar content
with st.sidebar:
    st.markdown("""
<h2 style="color: #4fd1c5; font-family: 'Orbitron', sans-serif; text-align: center;">
🧬 Navigation
</h2>
""", unsafe_allow_html=True)
    
    st.markdown("""
<div style="background: rgba(26, 32, 44, 0.8); padding : 1rem; border-radius: 10px; margin: 1rem 0;">
<h4 style="color: #fbbf24; margin-bottom: 0.5rem;">Quick Stats</h4>
<p style="color: #e2e8f0; font-size: 0.9rem; margin: 0.5rem 0;">
<strong>ATP per glucose:</strong> 32-38<br>
<strong>Daily ATP turnover:</strong> ~65 kg<br>
<strong>Gut microbes:</strong> ~100 trillion<br>
<strong>DNA repair events/day:</strong> ~1 million
</p>
</div>
""", unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
<h4 style="color: #ec4899; font-family: 'Orbitron', sans-serif;">About This App</h4>
<p style="color: #a0aec0; font-size: 0.85rem; line-height: 1.6;">
BioNourish explores the molecular mechanisms of human nutrition through interactive 
visualizations, detailed biochemical pathways, and educational content. From cellular 
respiration to gut microbiome metabolism, discover how food powers life at the molecular level.
</p>
""", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Quick navigation links
    st.markdown("""
<h4 style="color: #4fd1c5; font-family: 'Orbitron', sans-serif;">Jump to Section</h4>
""", unsafe_allow_html=True)
    
    if st.button("⚡ Energy Metabolism", use_container_width=True):
        st.session_state.current_section = 0
        st.rerun()
    if st.button("🧪 Essential Nutrients", use_container_width=True):
        st.session_state.current_section = 1
        st.rerun()
    if st.button("🦠 Gut Microbiome", use_container_width=True):
        st.session_state.current_section = 2
        st.rerun()
    if st.button("🧬 DNA & Repair", use_container_width=True):
        st.session_state.current_section = 3
        st.rerun()
    if st.button("🧠 Neurochemistry", use_container_width=True):
        st.session_state.current_section = 4
        st.rerun()
    if st.button("⚠️ Starvation Physiology", use_container_width=True):
        st.session_state.current_section = 5
        st.rerun()
    if st.button("🔬 Interactive Lab", use_container_width=True):
        st.session_state.current_section = 6
        st.rerun()
    
    st.markdown("---")
    
    # References
    with st.expander("📚 References & Sources"):
        st.markdown("""
<div style="color: #a0aec0; font-size: 0.8rem; line-height: 1.5;">
<p><strong>Scientific Sources:</strong></p>
<ul>
<li>Nelson, D.L. & Cox, M.M. (2017). Lehninger Principles of Biochemistry</li>
<li>Berg, J.M., Tymoczko, J.L., & Stryer, L. (2015). Biochemistry</li>
<li>PubMed Central - Metabolism Research</li>
<li>Nature Reviews Molecular Cell Biology</li>
<li>Cell Metabolism Journal</li>
<li>Journal of Biological Chemistry</li>
</ul>
<p><strong>Image Credits:</strong></p>
<ul>
<li>RCSB Protein Data Bank</li>
<li>PubChem - NCBI</li>
<li>Khan Academy</li>
<li>Microbe Notes</li>
<li>Nature Publishing Group</li>
</ul>
</div>
""", unsafe_allow_html=True)
    
    # App version
    st.markdown("""
<div style="text-align: center; margin-top: 2rem; padding-top: 1rem; border-top: 1px solid rgba(99, 102, 241, 0.3);">
<p style="color: #64748b; font-size: 0.8rem; margin: 0;">
BioNourish v1.0<br>
© 2024 Molecular Nutrition Project
</p>
</div>
""", unsafe_allow_html=True)

# Run the app
if __name__ == "__main__":
    pass
            
           