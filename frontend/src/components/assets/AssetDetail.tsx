import { Box, Typography, Paper, Grid, Divider, Skeleton } from '@mui/material';
import { Asset } from '../../types/asset.types';
import StatusChip from '../common/StatusChip';
import ErrorAlert from '../common/ErrorAlert';
import { formatDate, formatShortDate, capitalize, formatCurrency } from '../../utils/formatters';

interface AssetDetailProps {
  data: Asset | null;
  loading: boolean;
  error: string | null;
}

export default function AssetDetail({ data, loading, error }: AssetDetailProps) {
  if (error) return <ErrorAlert message={error} />;
  if (loading) {
    return (
      <Paper sx={{ p: 3 }}>
        {Array.from({ length: 8 }).map((_, i) => (
          <Skeleton key={i} height={40} sx={{ mb: 1 }} />
        ))}
      </Paper>
    );
  }
  if (!data) return null;

  return (
    <Paper sx={{ p: 3 }}>
      <Typography variant="h6" gutterBottom>
        {data.asset_tag}
      </Typography>
      <Divider sx={{ mb: 2 }} />
      <Grid container spacing={2}>
        <Grid item xs={12} sm={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Name
          </Typography>
          <Typography>{data.name}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Category
          </Typography>
          <Typography>{capitalize(data.category)}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Status
          </Typography>
          <StatusChip status={data.status} />
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Serial Number
          </Typography>
          <Typography>{data.serial_number}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Brand
          </Typography>
          <Typography>{data.brand}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Model
          </Typography>
          <Typography>{data.model}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Location
          </Typography>
          <Typography>{capitalize(data.location)}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Purchase Date
          </Typography>
          <Typography>{formatShortDate(data.purchase_date)}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Purchase Cost
          </Typography>
          <Typography>{formatCurrency(data.purchase_cost)}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Warranty Expiry
          </Typography>
          <Typography>{data.warranty_expiry ? formatShortDate(data.warranty_expiry) : 'N/A'}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Assigned To
          </Typography>
          <Typography>{data.assigned_to_name || 'Unassigned'}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Created By
          </Typography>
          <Typography>{data.created_by_name}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Created At
          </Typography>
          <Typography>{formatDate(data.created_at)}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Updated At
          </Typography>
          <Typography>{formatDate(data.updated_at)}</Typography>
        </Grid>
      </Grid>
    </Paper>
  );
}
