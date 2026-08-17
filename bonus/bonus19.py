import streamlit as st
from PIL import Image

def color_to_grayscale(source_img):
    #create a pillow image instance
    img = Image.open(source_img)
    #convert the pillow image to grayscale
    gray_img = img.convert("L")
    return gray_img

st.title("Color to gray-scale image")
st.subheader("Upload your image")
st.info("Message")
upload_file = st.file_uploader("Upload your image")

#expander
with st.expander("Start camera:"):
    # start camera
    camera_image = st.camera_input("Camera")
if camera_image:
    # render the grayscale image in the browser
    st.image(color_to_grayscale(camera_image))
if upload_file:
    # render the grayscale image in the browser
    st.image(color_to_grayscale(upload_file))
