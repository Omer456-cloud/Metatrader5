<?php
// Load configuration
require_once __DIR__ . '/config.php';

header('Content-Type: application/json');

// Get the action (buy or sell) from POST request
$action = isset($_POST['action']) ? $_POST['action'] : '';

if (empty($action) || !in_array($action, ['buy', 'sell'])) {
    echo json_encode([
        'success' => false,
        'message' => 'Invalid action. Must be "buy" or "sell".'
    ]);
    exit;
}

// Path to Python script
$pythonScript = PYTHON_SCRIPT;

// Check if Python script exists
if (!file_exists($pythonScript)) {
    echo json_encode([
        'success' => false,
        'message' => 'Python script not found. Please ensure mt5_trade.py exists.'
    ]);
    exit;
}

// Execute Python script with action parameter
// Use configured Python path
$pythonPath = PYTHON_PATH;
$command = escapeshellcmd($pythonPath) . ' ' . escapeshellarg($pythonScript) . ' ' . escapeshellarg($action);

// Execute command and capture output
$output = [];
$returnCode = 0;
exec($command . ' 2>&1', $output, $returnCode);

// Combine output lines
$outputString = implode("\n", $output);

// Check if execution was successful
if ($returnCode === 0) {
    // Try to decode JSON response from Python script
    $jsonResponse = json_decode($outputString, true);
    
    if ($jsonResponse !== null) {
        // Check if Python script returned success=false
        if (isset($jsonResponse['success']) && $jsonResponse['success'] === false) {
            echo json_encode([
                'success' => false,
                'message' => $jsonResponse['message'] ?? 'Unknown error from Python script',
                'python_output' => $outputString
            ]);
        } else {
            echo json_encode([
                'success' => true,
                'message' => $jsonResponse['message'] ?? "{$action} order executed successfully",
                'data' => $jsonResponse
            ]);
        }
    } else {
        echo json_encode([
            'success' => true,
            'message' => "{$action} order executed successfully",
            'output' => $outputString
        ]);
    }
} else {
    // Try to parse JSON error from output
    $jsonResponse = json_decode($outputString, true);
    if ($jsonResponse !== null && isset($jsonResponse['message'])) {
        echo json_encode([
            'success' => false,
            'message' => $jsonResponse['message'],
            'return_code' => $returnCode,
            'debug_output' => $outputString
        ]);
    } else {
        echo json_encode([
            'success' => false,
            'message' => "Error executing Python script: {$outputString}",
            'return_code' => $returnCode,
            'command' => $command
        ]);
    }
}
?>

