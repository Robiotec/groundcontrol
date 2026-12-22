#include "CustomPlugin.h"

#include <QtCore/QApplicationStatic>
#include <QtCore/QFile>
#include <QtQml/QQmlApplicationEngine>

Q_APPLICATION_STATIC(CustomPlugin, _customPluginInstance);

QUrl CustomOverrideInterceptor::intercept(const QUrl& url, QQmlAbstractUrlInterceptor::DataType type)
{
    if ((type != QQmlAbstractUrlInterceptor::UrlString) || (url.scheme() != QStringLiteral("qrc"))) {
        return url;
    }

    const QString overridePath = QStringLiteral("/Custom") + url.path();
    if (!QFile::exists(QStringLiteral(":") + overridePath)) {
        return url;
    }

    QUrl result;
    result.setScheme(QStringLiteral("qrc"));
    result.setPath(overridePath);
    return result;
}

CustomPlugin::CustomPlugin(QObject* parent)
    : QGCCorePlugin(parent)
{}

QGCCorePlugin* CustomPlugin::instance()
{
    return _customPluginInstance();
}

QQmlApplicationEngine* CustomPlugin::createQmlApplicationEngine(QObject* parent)
{
    QQmlApplicationEngine* const qmlEngine = QGCCorePlugin::createQmlApplicationEngine(parent);
    qmlEngine->addUrlInterceptor(&_urlInterceptor);
    return qmlEngine;
}

void CustomPlugin::destroyQmlApplicationEngine(QQmlApplicationEngine* qmlEngine)
{
    if (qmlEngine) {
        qmlEngine->removeUrlInterceptor(&_urlInterceptor);
    }
    QGCCorePlugin::destroyQmlApplicationEngine(qmlEngine);
}
