import { useState } from 'react';
import styles from './page.module.css';

export default function FileUpload({ onUploadSuccess }) {
    const [file, setFile] = useState(null);
    const [message, setMessage] = useState('');

    const handleFileChange = (e) => {
        setFile(e.target.files[0]);
    };

    const handleUpload = async () => {
        if (!file) {
            setMessage('Please select a file first.');
            return;
        }

        const formData = new FormData();
        formData.append('file', file);

        try {
            const res = await fetch('http://localhost:8000/files/upload/', {
                method: 'POST',
                body: formData
            });

            const data = await res.json();

            if (res.ok) {
                setMessage(data.message);
                onUploadSuccess(); // Refresh file list after upload
            } else {
                setMessage(data.error || 'Upload failed.');
            }
        } catch (error) {
            console.error(error);
            setMessage('An error occurred.');
        }
    };

    return (
        <div className={styles.container}>
            <h2>Upload File</h2>
            <div className={styles.uploadDiv}>
                <input type="file" onChange={handleFileChange} />
                <button onClick={handleUpload}>Upload</button>
            </div>
            {message && <p>{message}</p>}
        </div>
    );
}
