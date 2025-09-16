import { useState } from 'react';
import FileUpload from './components/FileUpload';
import FileList from './components/FileList';
import StorageStats from './components/StorageStats';

export default function FileVaultPage() {
    const [refreshFlag, setRefreshFlag] = useState(0);

    const handleUploadSuccess = () => {
        setRefreshFlag(prev => prev + 1);
    };

    return (
        <div style={{ padding: '20px' }}>
            <h1>File Vault</h1>
            <FileUpload onUploadSuccess={handleUploadSuccess} />
            <hr />
            <StorageStats />
            <hr />
            <FileList refreshFlag={refreshFlag} />
        </div>
    );
}
