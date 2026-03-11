import { useParams } from 'react-router-dom';
import PageHeader from '../components/layout/PageHeader';
import AssetDetail from '../components/assets/AssetDetail';
import { useAssetDetail } from '../hooks/useAssets';

export default function AssetDetailPage() {
  const { id } = useParams<{ id: string }>();
  const { data, loading, error } = useAssetDetail(id);

  return (
    <>
      <PageHeader title="Asset Details" />
      <AssetDetail data={data} loading={loading} error={error} />
    </>
  );
}
