# 🖼️ Image Gallery from Google Cloud

This project is a simple web application that displays an image gallery. The images are fetched from a Google Cloud BigQuery table, which stores Google Cloud Storage (GCS) URIs, and then displayed on a web page. The backend is built with Flask, and the frontend uses plain HTML, CSS, and JavaScript.

## ✨ Features

*   **Dynamic Image Loading**: Fetches image URIs from a BigQuery table.
*   **Google Cloud Storage Integration**: Converts GCS URIs to publicly accessible HTTP URLs.
*   **Responsive Design**: Image gallery adapts to different screen sizes.
*   **Simple & Clean UI**: A straightforward interface for viewing images.

## 🚀 Getting Started

These instructions will get you a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

Before you begin, ensure you have the following installed:

*   Python 3.x
*   `pip` (Python package installer)
*   Google Cloud SDK (for `gcloud` CLI and authentication)

### 🔑 Service Account Key

This application requires a Google Cloud service account key with permissions to read from BigQuery.

1.  **Create a Service Account**:
    *   Go to the [Google Cloud Console](https://console.cloud.google.com/).
    *   Navigate to `IAM & Admin` > `Service Accounts`.
    *   Click `+ CREATE SERVICE ACCOUNT`.
    *   Provide a name and description.
    *   Grant the `BigQuery Data Viewer` role (or a custom role with `bigquery.tables.getData` permission) to this service account.
2.  **Generate a JSON Key**:
    *   After creating the service account, click on it.
    *   Go to the `Keys` tab.
    *   Click `ADD KEY` > `Create new key`.
    *   Select `JSON` as the key type and click `CREATE`.
    *   A JSON file will be downloaded. Rename this file to `service-account-key.json` and place it in the root directory of this project.

### 📊 BigQuery Table Setup

The application expects a BigQuery table containing a `gs_uri` column.

1.  **Create a Dataset and Table**:
    *   In the Google Cloud Console, navigate to `BigQuery`.
    *   Create a new dataset (e.g., `my_dataset`).
    *   Create a new table within that dataset (e.g., `my_images_table`).
    *   Ensure the table has a column named `gs_uri` of type `STRING`.
2.  **Populate the Table**:
    *   Insert rows into your table where the `gs_uri` column contains valid Google Cloud Storage URIs (e.g., `gs://your-bucket-name/path/to/your-image.jpg`).
    *   Make sure the GCS objects are publicly accessible or that the service account has appropriate permissions to access them.

### Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/your-username/pub-image-hosting.git
    cd pub-image-hosting
    ```
    *(Note: Replace `https://github.com/your-username/pub-image-hosting.git` with the actual repository URL if different.)*

2.  **Install Python dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

### Configuration

Update the BigQuery query in `backend.py` (line 43) with your specific `project_id`, `dataset_id`, and `table_id`:

```python
# backend.py
query = """
    SELECT
        gs_uri
    FROM
        `your_project_id.your_dataset_id.your_table_id`
    LIMIT 100
"""
```

### Running the Application

1.  **Start the Flask backend**:
    ```bash
    python backend.py
    ```
    The application will run on `http://0.0.0.0:5000`.

2.  **Access the frontend**:
    Open your web browser and navigate to `http://localhost:5000`.

## 📁 Project Structure

```
.
├── backend.py              # Flask backend application
├── requirements.txt        # Python dependencies
├── service-account-key.json # Google Cloud service account key (PLACEHOLDER)
├── html/
│   └── index.html          # Frontend HTML page
├── css/
│   └── style.css           # Frontend CSS styles
└── js/
    └── script.js           # Frontend JavaScript for image loading
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE.md file for details. (Note: A `LICENSE.md` file is not included in this project. You may want to create one.)

## 📞 Contact

For any questions or feedback, please open an issue in the repository.