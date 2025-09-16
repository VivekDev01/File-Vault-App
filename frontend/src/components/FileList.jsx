import { useEffect, useState } from 'react';
import styles from './page.module.css';

export default function FileList({ refreshFlag }) {
    const [files, setFiles] = useState([]);
    const [filters, setFilters] = useState({
        name: '',
        fileType: '',
        minSize: '',
        maxSize: '',
        startDate: '',
        endDate: ''
    });

    useEffect(() => {
        fetchFiles();
    }, [refreshFlag, filters]);

    const fetchFiles = async () => {
        try {
            const params = new URLSearchParams();

            if (filters.name) params.append('name', filters.name);
            if (filters.fileType) params.append('file_type', filters.fileType);
            if (filters.minSize) params.append('min_size', filters.minSize);
            if (filters.maxSize) params.append('max_size', filters.maxSize);
            if (filters.startDate) params.append('start_date', filters.startDate);
            if (filters.endDate) params.append('end_date', filters.endDate);

            const res = await fetch(`http://localhost:8000/files/list/?${params.toString()}`);
            const data = await res.json();
            setFiles(data);
        } catch (error) {
            console.error('Failed to fetch files:', error);
        }
    };

    const handleChange = (e) => {
        const { name, value } = e.target;
        setFilters(prev => ({ ...prev, [name]: value }));
    };

    return (
        <div className={styles.container}>
            <h2>File List</h2>

            {/* Search and Filters */}
            <div style={{ marginBottom: '20px' }}>
                <input
                    type="text"
                    name="name"
                    placeholder="Search by filename"
                    value={filters.name}
                    onChange={handleChange}
                    style={{ marginRight: '10px' }}
                />
                <select name="fileType" value={filters.fileType} onChange={handleChange} style={{ marginRight: '10px' }}>
                    <option value="">All Types</option>
                    <option value="image/png">PNG</option>
                    <option value="image/jpeg">JPEG</option>
                    <option value="application/pdf">PDF</option>
                    <option value="text/plain">Text</option>
                    {/* Add more types as needed */}
                </select>
                <input
                    type="number"
                    name="minSize"
                    placeholder="Min size (bytes)"
                    value={filters.minSize}
                    onChange={handleChange}
                    style={{ marginRight: '10px', width: '120px' }}
                />
                <input
                    type="number"
                    name="maxSize"
                    placeholder="Max size (bytes)"
                    value={filters.maxSize}
                    onChange={handleChange}
                    style={{ marginRight: '10px', width: '120px' }}
                />
                <input
                    type="date"
                    name="startDate"
                    value={filters.startDate}
                    onChange={handleChange}
                    style={{ marginRight: '10px' }}
                />
                <input
                    type="date"
                    name="endDate"
                    value={filters.endDate}
                    onChange={handleChange}
                    style={{ marginRight: '10px' }}
                />
            </div>

            {/* File Table */}
            <table border="1" cellPadding="8" style={{ borderCollapse: 'collapse', width: '100%' }}>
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
                            <td colSpan="6">No files found.</td>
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
