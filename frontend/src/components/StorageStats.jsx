import { useEffect, useState } from 'react';
import styles from './page.module.css';

export default function StorageStats() {
    const [stats, setStats] = useState(null);

    useEffect(() => {
        fetchStats();
    }, []);

    const fetchStats = async () => {
        try {
            const res = await fetch('http://localhost:8000/files/stats/');
            const data = await res.json();
            setStats(data);
        } catch (error) {
            console.error('Failed to fetch storage stats:', error);
        }
    };

    if (!stats) {
        return <div>Loading...</div>;
    }

    return (
        <div className={styles.container}>
            <h2>Storage Statistics</h2>
            <ul>
                <li>Total Files Stored: {stats.file_count}</li>
                <li>Total Size: {stats.total_size} bytes</li>
                <li>Total References: {stats.total_references}</li>
                <li>Saved Space: {stats.saved_space} bytes</li>
            </ul>
        </div>
    );
}
