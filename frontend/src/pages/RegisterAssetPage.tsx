import { useNavigate } from 'react-router-dom';
import { Snackbar, Alert } from '@mui/material';
import PageHeader from '../components/layout/PageHeader';
import AssetForm from '../components/assets/AssetForm';
import { useCreateAsset } from '../hooks/useAssets';

export default function RegisterAssetPage() {
  const navigate = useNavigate();
  const { mutate, loading, error, success } = useCreateAsset();

  const handleSubmit = async (data: any) => {
    await mutate(data);
  };

  return (
    <>
      <PageHeader title="Register Asset" />
      <AssetForm onSubmit={handleSubmit} loading={loading} error={error} />
      <Snackbar
        open={success}
        autoHideDuration={2000}
        onClose={() => navigate('/assets')}
      >
        <Alert severity="success" variant="filled">
          Asset registered successfully!
        </Alert>
      </Snackbar>
    </>
  );
}
