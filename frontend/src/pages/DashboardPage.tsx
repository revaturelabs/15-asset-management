import { Typography, Grid, Card, CardContent } from '@mui/material';
import PageHeader from '../components/layout/PageHeader';
import { useAssetList } from '../hooks/useAssets';

export default function DashboardPage() {
  const { data, total, loading } = useAssetList({ page: 1, limit: 100 });

  const availableCount = data.filter((a) => a.status === 'available').length;
  const assignedCount = data.filter((a) => a.status === 'assigned').length;
  const inRepairCount = data.filter((a) => a.status === 'in_repair').length;
  const retiredCount = data.filter((a) => a.status === 'retired').length;
  const lostCount = data.filter((a) => a.status === 'lost').length;

  const stats = [
    { label: 'Total Assets', value: total, color: '#1976d2' },
    { label: 'Available', value: availableCount, color: '#2e7d32' },
    { label: 'Assigned', value: assignedCount, color: '#0288d1' },
    { label: 'In Repair', value: inRepairCount, color: '#ed6c02' },
    { label: 'Retired', value: retiredCount, color: '#757575' },
    { label: 'Lost', value: lostCount, color: '#d32f2f' },
  ];

  return (
    <>
      <PageHeader title="Dashboard" />
      <Grid container spacing={3}>
        {stats.map((stat) => (
          <Grid item xs={12} sm={6} md={4} lg={2} key={stat.label}>
            <Card>
              <CardContent>
                <Typography variant="subtitle2" color="text.secondary">
                  {stat.label}
                </Typography>
                <Typography variant="h4" sx={{ color: stat.color, mt: 1 }}>
                  {loading ? '...' : stat.value}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </>
  );
}
