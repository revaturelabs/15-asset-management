import axiosInstance from './axiosInstance';
import { AssetCreatePayload, AssetUpdatePayload, AssetListParams } from '../types/asset.types';

export const assetsApi = {
  create: async (payload: AssetCreatePayload) => {
    const response = await axiosInstance.post('/api/v1/assets', payload);
    return response.data;
  },

  list: async (params: AssetListParams) => {
    const response = await axiosInstance.get('/api/v1/assets', { params });
    return response.data;
  },

  getById: async (id: string) => {
    const response = await axiosInstance.get(`/api/v1/assets/${id}`);
    return response.data;
  },

  update: async (id: string, payload: AssetUpdatePayload) => {
    const response = await axiosInstance.put(`/api/v1/assets/${id}`, payload);
    return response.data;
  },
};
