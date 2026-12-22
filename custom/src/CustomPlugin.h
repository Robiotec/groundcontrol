#pragma once

#include <QtQml/QQmlAbstractUrlInterceptor>

#include "QGCCorePlugin.h"

class QQmlApplicationEngine;

/// Redirects a "qrc:/<path>" request to "qrc:/Custom/<path>" when the Robiotec build ships a replacement.
class CustomOverrideInterceptor : public QQmlAbstractUrlInterceptor
{
public:
    QUrl intercept(const QUrl& url, QQmlAbstractUrlInterceptor::DataType type) final;
};

/// Core plugin for the Robiotec build. It only applies the branding resources registered in custom/CMakeLists.txt.
class CustomPlugin : public QGCCorePlugin
{
    Q_OBJECT

public:
    explicit CustomPlugin(QObject* parent = nullptr);

    static QGCCorePlugin* instance();

    QQmlApplicationEngine* createQmlApplicationEngine(QObject* parent) final;
    void destroyQmlApplicationEngine(QQmlApplicationEngine* qmlEngine) final;

private:
    CustomOverrideInterceptor _urlInterceptor;
};
