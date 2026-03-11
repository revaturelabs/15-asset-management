import { Chip } from '@mui/material';

const statusColorMap: Record<string, 'warning' | 'info' | 'success' | 'default' | 'error'> = {
  available: 'success',
  assigned: 'info',
  in_repair: 'warning',
  retired: 'default',
  lost: 'error',
};

interface StatusChipProps {
  status: string;
}

export default function StatusChip({ status }: StatusChipProps) {
  const color = statusColorMap[status] || 'default';
  const label = status
    .split('_')
    .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
    .join(' ');

  return <Chip label={label} color={color} size="small" />;
}
