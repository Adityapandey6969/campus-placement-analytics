import React, { useEffect, useState } from 'react';
import { Box, Typography, Grid, Paper, CircularProgress, Button } from '@mui/material';
import { Download as DownloadIcon } from '@mui/icons-material';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ArcElement,
  PointElement,
  LineElement
} from 'chart.js';
import { Bar, Doughnut } from 'react-chartjs-2';
import api from '../../services/api';

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ArcElement,
  PointElement,
  LineElement
);

interface KPIStats {
  totalStudents: number;
  placedStudents: number;
  totalCompanies: number;
  activeJobs: number;
}

interface DepartmentStat {
  department: string;
  total: number;
  placed: number;
}

interface ApplicationStat {
  status: string;
  count: number;
}

interface AnalyticsData {
  kpis: KPIStats;
  departmentStats: DepartmentStat[];
  applicationStats: ApplicationStat[];
}

const Analytics: React.FC = () => {
  const [data, setData] = useState<AnalyticsData | null>(null);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string>('');

  useEffect(() => {
    fetchAnalytics();
  }, []);

  const fetchAnalytics = async () => {
    try {
      setLoading(true);
      const response = await api.get('/analytics/dashboard');
      setData(response.data);
      setError('');
    } catch (err: any) {
      console.error('Error fetching analytics:', err);
      setError(err.response?.data?.message || 'Failed to load analytics data. Ensure you are an Admin or Placement Officer.');
    } finally {
      setLoading(false);
    }
  };

  const handleExport = () => {
    if (!data) return;
    
    let csvContent = "data:text/csv;charset=utf-8,";
    csvContent += "Metric,Value\n";
    csvContent += `Total Students,${data.kpis.totalStudents}\n`;
    csvContent += `Placed Students,${data.kpis.placedStudents}\n`;
    csvContent += `Total Companies,${data.kpis.totalCompanies}\n`;
    csvContent += `Active Jobs,${data.kpis.activeJobs}\n`;
    
    csvContent += "\nDepartment,Total,Placed\n";
    data.departmentStats.forEach(dept => {
      csvContent += `${dept.department},${dept.total},${dept.placed}\n`;
    });
    
    csvContent += "\nApplication Status,Count\n";
    data.applicationStats.forEach(stat => {
      csvContent += `${stat.status},${stat.count}\n`;
    });
    
    const encodedUri = encodeURI(csvContent);
    const link = document.createElement("a");
    link.setAttribute("href", encodedUri);
    link.setAttribute("download", "campus_analytics_export.csv");
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  if (loading) {
    return (
      <Box sx={{ display: 'flex', justifyContent: 'center', mt: 4 }}>
        <CircularProgress />
      </Box>
    );
  }

  if (error) {
    return (
      <Box sx={{ mt: 2 }}>
        <Typography color="error">{error}</Typography>
      </Box>
    );
  }

  if (!data) return null;

  const departmentChartData = {
    labels: data.departmentStats.map(d => d.department),
    datasets: [
      {
        label: 'Total Students',
        data: data.departmentStats.map(d => d.total),
        backgroundColor: 'rgba(54, 162, 235, 0.6)',
      },
      {
        label: 'Placed Students',
        data: data.departmentStats.map(d => d.placed),
        backgroundColor: 'rgba(75, 192, 192, 0.6)',
      }
    ]
  };

  const applicationChartData = {
    labels: data.applicationStats.map(s => s.status.toUpperCase()),
    datasets: [
      {
        data: data.applicationStats.map(s => s.count),
        backgroundColor: [
          'rgba(255, 99, 132, 0.6)',
          'rgba(54, 162, 235, 0.6)',
          'rgba(255, 206, 86, 0.6)',
          'rgba(75, 192, 192, 0.6)',
          'rgba(153, 102, 255, 0.6)'
        ]
      }
    ]
  };

  return (
    <Box>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
        <Typography variant="h4" component="h1" fontWeight="bold">
          Analytics Dashboard
        </Typography>
        <Button 
          variant="contained" 
          startIcon={<DownloadIcon />} 
          onClick={handleExport}
        >
          Export Data
        </Button>
      </Box>

      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} sm={6} md={3}>
          <Paper sx={{ p: 2, textAlign: 'center', height: '100%' }}>
            <Typography color="text.secondary" gutterBottom>Total Students</Typography>
            <Typography variant="h3">{data.kpis.totalStudents}</Typography>
          </Paper>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Paper sx={{ p: 2, textAlign: 'center', height: '100%' }}>
            <Typography color="text.secondary" gutterBottom>Placed Students</Typography>
            <Typography variant="h3" color="success.main">{data.kpis.placedStudents}</Typography>
          </Paper>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Paper sx={{ p: 2, textAlign: 'center', height: '100%' }}>
            <Typography color="text.secondary" gutterBottom>Partner Companies</Typography>
            <Typography variant="h3">{data.kpis.totalCompanies}</Typography>
          </Paper>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Paper sx={{ p: 2, textAlign: 'center', height: '100%' }}>
            <Typography color="text.secondary" gutterBottom>Active Job Postings</Typography>
            <Typography variant="h3" color="primary.main">{data.kpis.activeJobs}</Typography>
          </Paper>
        </Grid>
      </Grid>

      <Grid container spacing={4}>
        <Grid item xs={12} md={8}>
          <Paper sx={{ p: 3, height: '100%' }}>
            <Typography variant="h6" gutterBottom>Department-wise Placements</Typography>
            <Box sx={{ height: 300, mt: 2 }}>
              <Bar 
                data={departmentChartData} 
                options={{ maintainAspectRatio: false }} 
              />
            </Box>
          </Paper>
        </Grid>
        <Grid item xs={12} md={4}>
          <Paper sx={{ p: 3, height: '100%' }}>
            <Typography variant="h6" gutterBottom>Application Statuses</Typography>
            <Box sx={{ height: 300, mt: 2, display: 'flex', justifyContent: 'center' }}>
              <Doughnut 
                data={applicationChartData} 
                options={{ maintainAspectRatio: false }} 
              />
            </Box>
          </Paper>
        </Grid>
      </Grid>
    </Box>
  );
};

export default Analytics;
