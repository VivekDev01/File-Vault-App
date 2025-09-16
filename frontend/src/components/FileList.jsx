import { useEffect, useState } from 'react';

export default function FileList({ refreshFlag }) {
    const [files, setFiles] = useState([]);

    useEffect(() => {
        fetchFiles();
    }, [refreshFlag]);

    const fetchFiles = async () => {
        try {
            const res = await fetch('http://localhost:8000/files/list/');
            const data = await res.json();
            setFiles(data);
        } catch (error) {
            console.error('Failed to fetch files:', error);
        }
    };

    return (
        <div>
            <h2>File List</h2>
            <table border="1" cellPadding="8" style={{ borderCollapse: 'collapse' }}>
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Name</th>
                        <th>Type</th>
                        <th>Size (bytes)</th>
                        <th>Uploaded At</th>
                        <th>Reference Count</th>
                    </tr>
                </thead>
                <tbody>
                    {files.length === 0 ? (
                        <tr>
                            <td colSpan="6">No files uploaded yet.</td>
                        </tr>
                    ) : (
                        files.map(file => (
                            <tr key={file.id}>
                                <td>{file.id}</td>
                                <td>{file.name}</td>
                                <td>{file.file_type}</td>
                                <td>{file.size}</td>
                                <td>{new Date(file.uploaded_at).toLocaleString()}</td>
                                <td>{file.reference_count}</td>
                            </tr>
                        ))
                    )}
                </tbody>
            </table>
        </div>
    );
}
