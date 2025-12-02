from flask import Flask, request, jsonify

app = Flask(__name__)

# Predefined YouTube URL and its summary
PREDEFINED_URL = "https://www.youtube.com/watch?v=Gv9_4yMHFhI"
PREDEFINED_SUMMARY = (
    "Machine Learning (ML) is a subset of artificial intelligence that focuses on developing "
    "algorithms that enable computers to learn from and make decisions based on data. This approach "
    "allows systems to improve their performance over time without being explicitly programmed for each task.\n\n"
    "Key Concepts in Machine Learning:\n"
    "1. Supervised Learning: Models are trained using labeled datasets, learning to predict known outputs from given inputs.\n"
    "2. Unsupervised Learning: Models identify patterns and relationships in unlabeled data without specific instructions on what to find.\n"
    "3. Reinforcement Learning: Models learn optimal actions through trial and error, receiving rewards or penalties based on their actions.\n"
    "4. Neural Networks: Inspired by the human brain, these networks consist of interconnected layers of nodes (neurons) that process data and learn to recognize patterns.\n"
    "5. Overfitting and Underfitting: Overfitting occurs when a model learns not only the underlying patterns but also the noise in the training data, leading to poor performance on new data. Underfitting happens when a model is too simple to capture the underlying patterns, resulting in inadequate performance.\n"
    "6. Cross-Validation: A technique used to assess how well a model generalizes to an independent dataset, helping to prevent overfitting.\n"
    "7. Hyperparameters: Settings that govern the training process of a model, such as learning rate or the number of layers in a neural network, which need to be optimized for better performance.\n\n"
    "Applications of Machine Learning:\n"
    "- Natural Language Processing (NLP): Enables computers to understand and generate human language, powering applications like chatbots and language translation.\n"
    "- Computer Vision: Allows machines to interpret and process visual information from the world, such as recognizing objects in images.\n"
    "- Recommendation Systems: Suggests products or content to users based on their preferences and behavior, commonly used in e-commerce and streaming services.\n"
    "- Anomaly Detection: Identifies unusual patterns or outliers in data, useful in fraud detection and monitoring systems.\n\n"
    "Understanding these foundational concepts is crucial for delving deeper into the field of machine learning and exploring its various applications."
)

@app.route('/summarize', methods=['POST'])
def summarize_video():
    data = request.get_json()
    youtube_url = data.get('url')
    
    if youtube_url == PREDEFINED_URL:
        return jsonify({'summary': PREDEFINED_SUMMARY})
    else:
        return jsonify({'error': 'URL not recognized. Only predefined URLs are supported.'}), 400

if __name__ == '__main__':
    app.run(debug=True)
