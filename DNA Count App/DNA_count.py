import streamlit as st
import pandas as pd
import altair as alt
from PIL import Image

image = Image.open(r'C:\Users\lenovo\OneDrive\Documents\VS Code\streamlit projects\DNA Count App\DNA Nucleotide Count Web App Logo.png')

st.image(image, use_container_width=True)

st.write('''
# DNA Nucleotide Count Web App

*This app is designed to count the nucleotide composition of input DNA.*

***
''')

st.header('Enter DNA sequence')

sequence_input = '>DNAQuery\nATGGTGCACCTGACTCCTGAGGAGAAGTCTGCC\nGTTACTGCCCTGTGGGGCAAGGTGAACGTGGAT\nGAAGTTGGTGGTGAGGCCCTGGGC'


sequence = st.text_area('Sequence Input', sequence_input, height=150)
sequence = sequence.splitlines()
sequence = sequence[1:]
sequence = ''.join(sequence)

st.write('''
***
''')

st.subheader('INPUT (DNA QUERY)')
sequence
st.subheader('OUTPUT (DNA NUCLEOTIDE COUNT)')

st.subheader('Print Dictionary')
def DNA_nucleotide_count(seq):
    d = dict([
        ('A', seq.count('A')),
        ('T', seq.count('T')),
        ('G', seq.count('G')),
        ('C', seq.count('C'))
    ])
    return d

x = DNA_nucleotide_count(sequence)
x_label = list(x)
x_values = list(x.values())
x






