const API_BASE = '/api';

/**
 * Normalizes relative backend asset paths (/data/...) to work properly with current origin.
 */
export function resolveAssetUrl(url) {
  if (!url) return null;
  if (url.startsWith('http://') || url.startsWith('https://') || url.startsWith('blob:') || url.startsWith('data:')) {
    return url;
  }
  // Remove duplicate leading slash if any
  return url.startsWith('/') ? url : `/${url}`;
}

async function request(url, options = {}) {
  const defaultHeaders = {
    'Content-Type': 'application/json',
    'Accept': 'application/json',
  };

  const config = {
    ...options,
    headers: {
      ...defaultHeaders,
      ...options.headers,
    },
  };

  try {
    const res = await fetch(url, config);
    if (!res.ok) {
      let errorDetail = `Request failed with status ${res.status}`;
      try {
        const errorJson = await res.json();
        if (errorJson.detail) {
          errorDetail = typeof errorJson.detail === 'string' ? errorJson.detail : JSON.stringify(errorJson.detail);
        }
      } catch {
        // use fallback errorDetail
      }
      throw new Error(errorDetail);
    }
    return await res.json();
  } catch (err) {
    console.error(`API Error on ${url}:`, err);
    throw err;
  }
}

export const api = {
  async getHealth() {
    return request(`${API_BASE}/health`);
  },

  async generateStory(payload) {
    return request(`${API_BASE}/generate-story`, {
      method: 'POST',
      body: JSON.stringify(payload),
    });
  },

  async getStory(storyId) {
    return request(`${API_BASE}/story/${storyId}`);
  },

  async listStories() {
    return request(`${API_BASE}/stories`);
  },

  async deleteStory(storyId) {
    return request(`${API_BASE}/story/${storyId}`, {
      method: 'DELETE',
    });
  },

  async retrySceneImage(storyId, sceneNumber) {
    return request(`${API_BASE}/story/${storyId}/scene/${sceneNumber}/image`, {
      method: 'POST',
    });
  },

  async retrySceneAudio(storyId, sceneNumber) {
    return request(`${API_BASE}/story/${storyId}/scene/${sceneNumber}/audio`, {
      method: 'POST',
    });
  },

  async getQuiz(storyId) {
    return request(`${API_BASE}/story/${storyId}/quiz`, {
      method: 'POST',
    });
  },

  getPdfUrl(storyId) {
    return `${API_BASE}/story/${storyId}/pdf`;
  },
};
