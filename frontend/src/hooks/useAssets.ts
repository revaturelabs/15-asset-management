import { useState, useEffect, useCallback } from 'react';
import { assetsApi } from '../api/assetsApi';
import { Asset, AssetListParams, AssetCreatePayload, AssetUpdatePayload } from '../types/asset.types';

export function useAssetList(params: AssetListParams) {
  const [data, setData] = useState<Asset[]>([]);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetch = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await assetsApi.list(params);
      setData(res.data);
      setTotal(res.pagination.total);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch assets');
    } finally {
      setLoading(false);
    }
  }, [JSON.stringify(params)]);

  useEffect(() => {
    fetch();
  }, [fetch]);

  return { data, total, loading, error, refetch: fetch };
}

export function useAssetDetail(id: string | undefined) {
  const [data, setData] = useState<Asset | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetch = useCallback(async () => {
    if (!id) return;
    setLoading(true);
    setError(null);
    try {
      const res = await assetsApi.getById(id);
      setData(res.data);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch asset');
    } finally {
      setLoading(false);
    }
  }, [id]);

  useEffect(() => {
    fetch();
  }, [fetch]);

  return { data, loading, error, refetch: fetch };
}

export function useCreateAsset() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState(false);

  const mutate = async (payload: AssetCreatePayload) => {
    setLoading(true);
    setError(null);
    setSuccess(false);
    try {
      await assetsApi.create(payload);
      setSuccess(true);
    } catch (err: any) {
      setError(err.message || 'Failed to register asset');
    } finally {
      setLoading(false);
    }
  };

  return { mutate, loading, error, success };
}

export function useUpdateAsset() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState(false);

  const mutate = async (id: string, payload: AssetUpdatePayload) => {
    setLoading(true);
    setError(null);
    setSuccess(false);
    try {
      await assetsApi.update(id, payload);
      setSuccess(true);
    } catch (err: any) {
      setError(err.message || 'Failed to update asset');
    } finally {
      setLoading(false);
    }
  };

  return { mutate, loading, error, success };
}
