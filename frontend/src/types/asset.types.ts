export interface Asset {
  _id: string;
  asset_tag: string;
  name: string;
  category: string;
  serial_number: string;
  brand: string;
  model: string;
  purchase_date: string;
  purchase_cost: number;
  warranty_expiry: string | null;
  location: string;
  status: string;
  assigned_to: string | null;
  assigned_to_name: string | null;
  created_by: string;
  created_by_name: string;
  version: number;
  created_at: string;
  updated_at: string;
}

export interface AssetCreatePayload {
  name: string;
  category: string;
  serial_number: string;
  brand: string;
  model: string;
  purchase_date: string;
  purchase_cost: number;
  warranty_expiry?: string;
  location: string;
  assigned_to?: string;
  assigned_to_name?: string;
}

export interface AssetUpdatePayload {
  name?: string;
  category?: string;
  serial_number?: string;
  brand?: string;
  model?: string;
  purchase_date?: string;
  purchase_cost?: number;
  warranty_expiry?: string;
  location?: string;
  status?: string;
  assigned_to?: string;
  assigned_to_name?: string;
  version: number;
}

export interface AssetListParams {
  page?: number;
  limit?: number;
  status?: string;
  category?: string;
  location?: string;
  search?: string;
}

export interface PaginatedResponse<T> {
  success: boolean;
  data: T[];
  pagination: {
    total: number;
    page: number;
    limit: number;
  };
}

export interface ApiResponse<T> {
  success: boolean;
  data: T;
  message: string;
}
