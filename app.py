import os
import gradio as gr
from gradio_client import Client, handle_file

client = Client("yisol/IDM-VTON")

def virtual_tryon(person_image, garment_image, description):

    if person_image is None or garment_image is None:
        raise gr.Error("Please upload both images.")

    job = client.submit(
        {
            "background": handle_file(person_image),
            "layers": [],
            "composite": None
        },
        handle_file(garment_image),
        description,
        True,
        False,
        30,
        42,
        api_name="/tryon"
    )

    result = job.result(timeout=300)

    return result[0]


app = gr.Interface(
    fn=virtual_tryon,
    inputs=[
        gr.Image(type="filepath", label="Upload Your Photo"),
        gr.Image(type="filepath", label="Upload Clothing"),
        gr.Textbox(label="Clothing Description")
    ],
    outputs=gr.Image(type="filepath", label="Virtual Try-On Result"),
    title="AI Virtual Try-On",
    description="Upload your photo and an upper-body garment to generate a virtual try-on.",
    submit_btn="Try On"
)

app.queue().launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
