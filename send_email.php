<?php
/**
 * PHP backend for Dodo Upholstery contact form
 * Handles form submissions and sends emails
 */

// Enable error reporting for debugging (disable in production)
error_reporting(E_ALL);
ini_set('display_errors', 0);
ini_set('log_errors', 1);

// CORS headers for cross-origin requests
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');
header('Content-Type: application/json');

// Handle preflight OPTIONS request
if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(200);
    exit();
}

// Only allow POST requests
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(['success' => false, 'message' => 'Method not allowed']);
    exit();
}

// Email configuration - UPDATE THESE WITH YOUR SETTINGS
define('RECIPIENT_EMAIL', 'ljupcobogoevski@gmail.com');
define('SENDER_EMAIL', 'noreply@dodoupholstery.com'); // Your domain email
define('WEBSITE_NAME', 'Dodo Upholstery');

try {
    // Get POST data
    $input = file_get_contents('php://input');
    $data = json_decode($input, true);
    
    // Validate JSON
    if (json_last_error() !== JSON_ERROR_NONE) {
        throw new Exception('Invalid JSON data');
    }
    
    // Sanitize and validate input
    $name = isset($data['name']) ? trim(strip_tags($data['name'])) : '';
    $email = isset($data['email']) ? trim(strip_tags($data['email'])) : '';
    $phone = isset($data['phone']) ? trim(strip_tags($data['phone'])) : '';
    $message = isset($data['message']) ? trim(strip_tags($data['message'])) : '';
    $subject = isset($data['subject']) ? trim(strip_tags($data['subject'])) : 'Website Contact Form';
    
    // Validate required fields
    if (empty($name) || empty($email) || empty($message)) {
        throw new Exception('Please fill in all required fields');
    }
    
    // Validate email format
    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
        throw new Exception('Please provide a valid email address');
    }
    
    // Prepare email subject
    $emailSubject = $subject . ' - ' . WEBSITE_NAME;
    
    // Prepare plain text email body
    $textBody = "New Contact Form Submission - " . WEBSITE_NAME . "\n\n";
    $textBody .= "Name: " . $name . "\n";
    $textBody .= "Email: " . $email . "\n";
    $textBody .= "Phone: " . ($phone ? $phone : 'Not provided') . "\n\n";
    $textBody .= "Message:\n" . $message . "\n\n";
    $textBody .= "---\n";
    $textBody .= "Submitted: " . date('Y-m-d H:i:s') . "\n";
    
    // Prepare HTML email body
    $htmlBody = '
    <html>
        <head>
            <style>
                body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
                .container { max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #ddd; border-radius: 10px; }
                .header { color: #2563eb; border-bottom: 2px solid #2563eb; padding-bottom: 10px; }
                .info { margin: 20px 0; }
                .info p { margin: 5px 0; }
                .message-box { background-color: #f3f4f6; padding: 15px; border-radius: 5px; margin: 20px 0; }
                .footer { color: #666; font-size: 12px; margin-top: 30px; border-top: 1px solid #ddd; padding-top: 10px; }
            </style>
        </head>
        <body>
            <div class="container">
                <h2 class="header">New Contact Form Submission - ' . WEBSITE_NAME . '</h2>
                
                <div class="info">
                    <p><strong>Name:</strong> ' . htmlspecialchars($name) . '</p>
                    <p><strong>Email:</strong> <a href="mailto:' . htmlspecialchars($email) . '">' . htmlspecialchars($email) . '</a></p>
                    <p><strong>Phone:</strong> ' . ($phone ? htmlspecialchars($phone) : 'Not provided') . '</p>
                </div>
                
                <div class="message-box">
                    <p><strong>Message:</strong></p>
                    <p>' . nl2br(htmlspecialchars($message)) . '</p>
                </div>
                
                <p class="footer">Submitted: ' . date('Y-m-d H:i:s') . '</p>
            </div>
        </body>
    </html>
    ';
    
    // Email headers
    $boundary = md5(time());
    $headers = "From: " . SENDER_EMAIL . "\r\n";
    $headers .= "Reply-To: " . $email . "\r\n";
    $headers .= "MIME-Version: 1.0\r\n";
    $headers .= "Content-Type: multipart/alternative; boundary=\"" . $boundary . "\"\r\n";
    
    // Prepare multipart email
    $emailBody = "--" . $boundary . "\r\n";
    $emailBody .= "Content-Type: text/plain; charset=UTF-8\r\n";
    $emailBody .= "Content-Transfer-Encoding: 7bit\r\n\r\n";
    $emailBody .= $textBody . "\r\n";
    $emailBody .= "--" . $boundary . "\r\n";
    $emailBody .= "Content-Type: text/html; charset=UTF-8\r\n";
    $emailBody .= "Content-Transfer-Encoding: 7bit\r\n\r\n";
    $emailBody .= $htmlBody . "\r\n";
    $emailBody .= "--" . $boundary . "--";
    
    // Send email
    $mailSent = mail(RECIPIENT_EMAIL, $emailSubject, $emailBody, $headers);
    
    if ($mailSent) {
        http_response_code(200);
        echo json_encode([
            'success' => true,
            'message' => 'Message sent successfully! We will get back to you soon.'
        ]);
    } else {
        throw new Exception('Failed to send email. Please try again later.');
    }
    
} catch (Exception $e) {
    http_response_code(400);
    echo json_encode([
        'success' => false,
        'message' => $e->getMessage()
    ]);
}
?>
