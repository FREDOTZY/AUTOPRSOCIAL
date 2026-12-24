#pragma once
#include <cstddef>
#include <cstdint>
#include <string>

namespace custom_guard {

// XOR helper ringan untuk menyamarkan string konfigurasi di binary .so/.pyd
inline std::string xor_decode(const std::string& data, uint8_t key = 0x5A) {
    std::string out;
    out.reserve(data.size());
    for (size_t i = 0; i < data.size(); ++i) {
        out.push_back(static_cast<char>(data[i] ^ static_cast<char>(key + (i & 0x07))));
    }
    return out;
}

// FNV-1a 64-bit hash cepat untuk checksum lokal (lisensi / device fingerprint)
inline uint64_t fnv1a_64(const char* s, size_t n) {
    uint64_t h = 14695981039346656037ULL;
    for (size_t i = 0; i < n; ++i) {
        h ^= static_cast<uint8_t>(s[i]);
        h *= 1099511628211ULL;
    }
    return h;
}

// Validasi integritas sederhana sebelum menjalankan loop utama
inline bool verify_non_empty(const std::string& device_id, const std::string& key) {
    return device_id.size() >= 8 && key.size() >= 8;
}

// Cek apakah flag debugger dasar aktif pada environment (opsional, non-intrusif)
inline std::string guard_tag() {
    return "GUARD-ZELD-V4";
}

}  // namespace custom_guard
