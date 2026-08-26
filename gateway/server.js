const express = require('express');
const http = require('http');
const WebSocket = require('ws');
const cors = require('cors');
const path = require('path');

const app = express();
const PORT = process.env.PORT || 3000;
const PYTHON_API_URL = process.env.PYTHON_API_URL || 'http://127.0.0.1:8080';

app.use(cors());
app.use(express.json());

// In-Memory Ring Buffer for High-Frequency Edge Telemetry
const telemetryBuffer = [];
const MAX_BUFFER_SIZE = 100;

// Health Endpoint
app.get('/health', (req, res) => {
    res.json({
        status: 'online',
        service: 'AgriNexus Node.js High-Throughput Edge IoT & Telemetry Gateway v3.0',
        runtime: `Node.js ${process.version}`,
        active_websocket_clients: wss ? wss.clients.size : 0,
        buffered_telemetry_frames: telemetryBuffer.length,
        python_upstream: PYTHON_API_URL,
        timestamp: new Date().toISOString()
    });
});

// Ingest Sensor & ISOBUS Telemetry Endpoint
app.post('/api/telemetry/ingest', (req, res) => {
    const payload = req.body || {};
    const telemetryFrame = {
        id: `frame_${Date.now()}`,
        source: payload.source || 'TRACTOR_ISOBUS_CAN',
        farm_id: payload.farm_id || 'AP-GNT-001',
        speed_kmh: payload.speed_kmh || (6.8 + Math.random() * 1.5),
        engine_rpm: payload.engine_rpm || Math.floor(1800 + Math.random() * 150),
        spray_rate_l_ha: payload.spray_rate_l_ha || 153.0,
        fuel_consumption_l_h: payload.fuel_consumption_l_h || 14.2,
        gps_latitude: payload.latitude || 16.5062,
        gps_longitude: payload.longitude || 80.6480,
        soil_moisture_pct: payload.soil_moisture_pct || 28.4,
        received_at: new Date().toISOString()
    };

    telemetryBuffer.push(telemetryFrame);
    if (telemetryBuffer.length > MAX_BUFFER_SIZE) {
        telemetryBuffer.shift();
    }

    // Broadcast to all connected WebSocket clients
    if (wss) {
        const msg = JSON.stringify({ type: 'TELEMETRY_UPDATE', data: telemetryFrame });
        wss.clients.forEach(client => {
            if (client.readyState === WebSocket.OPEN) {
                client.send(msg);
            }
        });
    }

    res.status(201).json({
        status: 'INGESTED',
        frame_id: telemetryFrame.id,
        broadcast_clients: wss ? wss.clients.size : 0
    });
});

// Latest Telemetry Buffer Endpoint
app.get('/api/telemetry/latest', (req, res) => {
    const latest = telemetryBuffer.length > 0 ? telemetryBuffer[telemetryBuffer.length - 1] : {
        id: `frame_baseline`,
        source: 'TRACTOR_ISOBUS_CAN',
        farm_id: 'AP-GNT-001',
        speed_kmh: 7.2,
        engine_rpm: 1850,
        spray_rate_l_ha: 153.0,
        fuel_consumption_l_h: 14.8,
        gps_latitude: 16.5062,
        gps_longitude: 80.6480,
        soil_moisture_pct: 28.5,
        received_at: new Date().toISOString()
    };
    res.json({
        status: 'success',
        count: telemetryBuffer.length,
        latest_frame: latest
    });
});

// Create HTTP and WebSocket Server
const server = http.createServer(app);
const wss = new WebSocket.Server({ server, path: '/ws/isobus' });

wss.on('connection', (ws, req) => {
    console.log(`[AgriNexus Gateway] WebSocket client connected from ${req.socket.remoteAddress}`);
    ws.send(JSON.stringify({
        type: 'CONNECTION_ACK',
        service: 'AgriNexus Node.js Gateway',
        protocol: 'ISO-11783-10 CAN-Bus Stream',
        timestamp: new Date().toISOString()
    }));

    ws.on('message', (message) => {
        try {
            const data = JSON.parse(message);
            console.log('[AgriNexus Gateway] Received client event:', data.type);
        } catch (e) {
            console.error('[AgriNexus Gateway] Invalid JSON received:', message);
        }
    });

    ws.on('close', () => {
        console.log('[AgriNexus Gateway] WebSocket client disconnected.');
    });
});

// Start Server
if (require.main === module) {
    server.listen(PORT, () => {
        console.log(`[AgriNexus] Node.js Edge Telemetry Gateway running on http://127.0.0.1:${PORT}`);
        console.log(`[AgriNexus] WebSocket ISO-11783 CAN-Bus streaming active at ws://127.0.0.1:${PORT}/ws/isobus`);
    });
}

module.exports = { app, server };
