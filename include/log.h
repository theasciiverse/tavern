/*
 *
 * log.h for Tavern
 *
 * Copyright 2026 terra2o and contributors
 *
 * Licensed under GPLv3
 *
 */

#ifndef LOG_H
#define LOG_H

#define LOG_HEIGHT 13
#define LOG_LINES 100
#define LOG_LINE_LEN 128

typedef enum LogSeverity {
    LOG_INFO,
    LOG_IMPORTANT,
    LOG_WARN,
    LOG_ERROR
} LogSeverity;

typedef struct LogLine {
    char text[LOG_LINE_LEN];
    int color_pair;
} LogLine;

typedef struct MessageLog {
    LogLine lines[LOG_LINES];
    int count;
} MessageLog;

void log_message(MessageLog *log, const char *msg, LogSeverity s);

/* Session log: off unless LOG_LEVEL is info or debug, then to stderr.
 * Every line of the message log is mirrored there; debug adds the keys. */
void session_log(const char *kind, const char *text);
void session_log_key(int ch);

#endif
