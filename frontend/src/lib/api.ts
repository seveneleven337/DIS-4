import {
  RecordCreate,
  RecordResponse,
  RecordSource,
  RecordUpdate,
} from "@/types/record";

const API_URL = "/api/records";

export interface ApiValidationDetail {
  msg?: string;
  loc?: (string | number)[];
}

interface ApiError {
  detail?: string | ApiValidationDetail[];
}

export class ApiValidationError extends Error {
  details: ApiValidationDetail[];

  constructor(message: string, details: ApiValidationDetail[] = []) {
    super(message);
    this.name = "ApiValidationError";
    this.details = details;
  }
}

async function handleResponse<T>(response: Response): Promise<T> {
  if (!response.ok) {
    const error: ApiError = await response.json().catch(() => ({}));

    if (Array.isArray(error.detail)) {
      const message = error.detail
        .map((item) => {
          const location = item.loc
            ?.filter((part) => part !== "body")
            .join(".");
          return location
            ? `${location}: ${item.msg ?? "Validation error"}`
            : item.msg ?? "Validation error";
        })
        .join("; ");

      throw new ApiValidationError(message, error.detail);
    }

    throw new Error(error.detail ?? `Request failed (${response.status})`);
  }

  if (response.status === 204) {
    return undefined as T;
  }

  return response.json() as Promise<T>;
}

export interface RecordStatistics {
  total: number;
  postgres: number;
  mongo: number;
  both: number;
}

export async function getRecordStatistics(): Promise<RecordStatistics> {
  const response = await fetch("/api/records/statistics", {
    method: "GET",
    cache: "no-store",
  });

  return handleResponse<RecordStatistics>(response);
}

export async function getRecords(
  source: RecordSource = "ALL",
  search = "",
  limit = 500,
  offset = 0,
): Promise<RecordResponse[]> {
  const params = new URLSearchParams({
    source,
    limit: String(limit),
    offset: String(offset),
  });

  const response = await fetch(`${API_URL}?${params.toString()}`, {
    method: "GET",
    cache: "no-store",
  });

  const records = await handleResponse<RecordResponse[]>(response);
  const normalizedSearch = search.trim().toLocaleLowerCase();

  if (!normalizedSearch) {
    return records;
  }

  return records.filter((record) =>
    JSON.stringify(record).toLocaleLowerCase().includes(normalizedSearch),
  );
}

export async function getRecord(
  orderId: string,
): Promise<RecordResponse> {
  const response = await fetch(
    `${API_URL}/${encodeURIComponent(orderId)}`,
    {
      method: "GET",
      cache: "no-store",
    },
  );

  return handleResponse<RecordResponse>(response);
}

export async function createRecord(
  record: RecordCreate,
): Promise<RecordResponse> {
  const response = await fetch(API_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(record),
    cache: "no-store",
  });

  return handleResponse<RecordResponse>(response);
}

export async function updateRecord(
  orderId: string,
  record: RecordUpdate,
): Promise<RecordResponse> {
  const response = await fetch(
    `${API_URL}/${encodeURIComponent(orderId)}`,
    {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(record),
    },
  );

  return handleResponse<RecordResponse>(response);
}

export async function deleteRecord(
  orderId: string,
  expectedVersion: number,
): Promise<void> {
  const response = await fetch(
    `${API_URL}/${encodeURIComponent(orderId)}?expected_version=${expectedVersion}`,
    {
      method: "DELETE",
    },
  );

  return handleResponse<void>(response);
}
