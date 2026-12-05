
PDF_TOOLS = [
    {
        "id": "merge_pdf",
        "title": "Merge PDFs",
        "description": "Combine multiple PDF files into one document.",
        "category": "Organize",
        "icon": "merge"
    },
    {
        "id": "split_pdf",
        "title": "Split PDF",
        "description": "Divide a PDF into separate documents.",
        "category": "Organize",
        "icon": "split"
    },
    {
        "id": "extract_pages",
        "title": "Extract Pages",
        "description": "Save selected pages as a separate PDF.",
        "category": "Organize",
        "icon": "extract"
    },
    {
        "id": "rotate_pages",
        "title": "Rotate Pages",
        "description": "Correct the orientation of PDF pages.",
        "category": "Organize",
        "icon": "rotate"
    },
    {
        "id": "reorder_pages",
        "title": "Reorder Pages",
        "description": "Arrange PDF pages in your preferred order.",
        "category": "Organize",
        "icon": "reorder"
    },
    {
        "id": "delete_pages",
        "title": "Delete Pages",
        "description": "Remove unwanted pages from a PDF.",
        "category": "Organize",
        "icon": "delete"
    },
    {
        "id": "compress_pdf",
        "title": "Compress PDF",
        "description": "Reduce PDF file size while preserving quality.",
        "category": "Optimize",
        "icon": "compress"
    },
    {
        "id": "images_to_pdf",
        "title": "Images to PDF",
        "description": "Combine images into a PDF document.",
        "category": "Convert",
        "icon": "images_to_pdf"
    },
    {
        "id": "pdf_to_images",
        "title": "PDF to Images",
        "description": "Convert PDF pages into image files.",
        "category": "Convert",
        "icon": "pdf_to_images"
    }
]



IMAGE_TOOLS = [
    {
        "id": "compress_image",
        "title": "Compress Images",
        "description": "Reduce image file sizes while maintaining visual quality.",
        "category": "Optimize",
        "icon": "compress_image"
    },
    {
        "id": "resize_image",
        "title": "Resize Images",
        "description": "Adjust image dimensions to suit your needs.",
        "category": "Edit",
        "icon": "resize_image"
    },
    {
        "id": "convert_image",
        "title": "Convert Image Format",
        "description": "Convert images between supported file formats.",
        "category": "Convert",
        "icon": "convert_image"
    },
    {
        "id": "crop_image",
        "title": "Crop Images",
        "description": "Remove unwanted areas from your images.",
        "category": "Edit",
        "icon": "crop_image"
    }
]

ALL_TOOLS = PDF_TOOLS + IMAGE_TOOLS

TOOL_INDEX = {
    tool["id"]: tool
    for tool in ALL_TOOLS
}


def get_tool_by_id(tool_id):
    return TOOL_INDEX.get(tool_id)