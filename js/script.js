document.addEventListener('DOMContentLoaded', () => {
    const imageGallery = document.getElementById('image-gallery');

    // Function to fetch images from the backend
    async function fetchImages() {
        try {
            const response = await fetch('/api/images'); // Assuming a backend endpoint /api/images
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            const images = await response.json();
            displayImages(images);
        } catch (error) {
            console.error('Error fetching images:', error);
            imageGallery.innerHTML = '<p>Failed to load images. Please try again later.</p>';
        }
    }

    // Function to display images
    function displayImages(images) {
        if (images.length === 0) {
            imageGallery.innerHTML = '<p>No images found.</p>';
            return;
        }
        images.forEach(image => {
            const imgElement = document.createElement('img');
            imgElement.src = image.gcs_uri; // Assuming the backend returns a gcs_uri field
            imgElement.alt = image.description || 'Event Image'; // Assuming a description field
            imageGallery.appendChild(imgElement);
        });
    }

    // Initial fetch when the page loads
    fetchImages();
});