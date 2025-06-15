#
# Conditional build:
%bcond_with	tests		# unit tests
#
Summary:	AWS SDK for C++
Summary(pl.UTF-8):	Biblioteki AWS SDK dla C++
Name:		aws-sdk-cpp
Version:	1.11.588
Release:	1
License:	Apache v2.0
Group:		Libraries
#Source0Download: https://github.com/aws/aws-sdk-cpp/tags
Source0:	https://github.com/aws/aws-sdk-cpp/archive/%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	1e273bf39a4716ef2bc1f8d7640a4603
URL:		https://github.com/aws/aws-sdk-cpp
BuildRequires:	aws-c-auth-devel
BuildRequires:	aws-c-cal-devel
BuildRequires:	aws-c-common-devel
BuildRequires:	aws-c-compression-devel
BuildRequires:	aws-c-event-stream-devel
BuildRequires:	aws-c-http-devel
BuildRequires:	aws-c-io-devel
BuildRequires:	aws-c-mqtt-devel
BuildRequires:	aws-c-s3-devel
BuildRequires:	aws-c-sdkutils-devel
BuildRequires:	aws-checksums-devel
BuildRequires:	aws-crt-cpp-devel
BuildRequires:	cmake >= 3.13
BuildRequires:	curl-devel
BuildRequires:	gcc >= 5:3.2
BuildRequires:	libstdc++-devel >= 6:4.7
BuildRequires:	openssl-devel
BuildRequires:	python3 >= 1:3
BuildRequires:	rpmbuild(macros) >= 1.605
BuildRequires:	zlib-devel
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The AWS SDK for C++ provides a modern C++ (version C++ 11 or later)
interface for Amazon Web Services (AWS). It is meant to be performant
and fully functioning with low- and high-level SDKs, while minimizing
dependencies and providing platform portability (Windows, OSX, Linux
and mobile).

%description -l pl.UTF-8
AWS SDK dla C++ udostępnia interfejs we współczesnym C++ (dla C++ 11
lub nowszych) do usług AWS (Amazon Web Services). Ma być zgodnym i w
pełni funkcjonalnym SDK niskiego i wysokiego poziomu, minimalizującym
zależności i zapewniającym przenośność między platformami (Windows, OS
X, Linux i systemy przenośne).

%package devel
Summary:	Header files for AWS SDK C++ libraries
Summary(pl.UTF-8):	Pliki nagłówkowe bibliotek AWS SDK C++
Group:		Development/Libraries
Requires:	%{name} = %{version}-%{release}
Requires:	aws-c-auth-devel
Requires:	aws-c-cal-devel
Requires:	aws-c-common-devel
Requires:	aws-c-compression-devel
Requires:	aws-c-event-stream-devel
Requires:	aws-c-http-devel
Requires:	aws-c-io-devel
Requires:	aws-c-mqtt-devel
Requires:	aws-c-s3-devel
Requires:	aws-c-sdkutils-devel
Requires:	aws-checksums-devel
Requires:	aws-crt-cpp-devel
Requires:	curl-devel
Requires:	libstdc++-devel >= 6:4.7

%description devel
Header files for AWS SDK C++ libraries.

%description devel -l pl.UTF-8
Pliki nagłówkowe bibliotek AWS SDK C++.

%prep
%setup -q

%build
install -d build
cd build
%cmake .. \
	%{!?with_tests:-DAUTORUN_UNIT_TESTS=OFF} \
	-DBUILD_DEPS=OFF \
	%{!?with_tests:-DENABLE_TESTING=OFF}

%{__make}

%if %{with tests}
%{__make} test
%endif

%install
rm -rf $RPM_BUILD_ROOT

%{__make} -C build install \
	DESTDIR=$RPM_BUILD_ROOT

# kill C++ flags polution
%{__sed} -i -e 's/ -fno-exceptions -std=c++11//' $RPM_BUILD_ROOT%{_pkgconfigdir}/*.pc
# fix buggy flags
%{__sed} -i -e '/^Libs\.private:/ s/-lAWS::/-l/g' $RPM_BUILD_ROOT%{_pkgconfigdir}/aws-cpp-sdk-core.pc

%if %{with tests}
%{__rm} $RPM_BUILD_ROOT%{_libdir}/libtesting-resources.so
%{__rm} -r $RPM_BUILD_ROOT%{_libdir}/cmake/testing-resources
%{__rm} $RPM_BUILD_ROOT%{_pkgconfigdir}/testing-resources.pc
%endif

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc CHANGELOG.md NOTICE.txt README.md
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-AWSMigrationHub.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-access-management.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-accessanalyzer.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-account.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-acm-pca.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-acm.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-amp.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-amplify.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-amplifybackend.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-amplifyuibuilder.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-apigateway.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-apigatewaymanagementapi.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-apigatewayv2.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-appconfig.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-appconfigdata.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-appfabric.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-appflow.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-appintegrations.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-application-autoscaling.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-application-insights.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-application-signals.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-applicationcostprofiler.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-appmesh.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-apprunner.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-appstream.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-appsync.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-apptest.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-arc-zonal-shift.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-artifact.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-athena.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-auditmanager.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-autoscaling-plans.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-autoscaling.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-awstransfer.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-b2bi.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-backup-gateway.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-backup.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-backupsearch.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-batch.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-bcm-data-exports.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-bcm-pricing-calculator.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-bedrock-agent-runtime.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-bedrock-agent.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-bedrock-data-automation-runtime.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-bedrock-data-automation.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-bedrock-runtime.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-bedrock.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-billing.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-billingconductor.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-braket.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-budgets.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ce.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-chatbot.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-chime-sdk-identity.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-chime-sdk-media-pipelines.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-chime-sdk-meetings.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-chime-sdk-messaging.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-chime-sdk-voice.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-chime.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cleanrooms.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cleanroomsml.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cloud9.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cloudcontrol.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-clouddirectory.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cloudformation.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cloudfront-keyvaluestore.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cloudfront.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cloudhsm.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cloudhsmv2.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cloudsearch.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cloudsearchdomain.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cloudtrail-data.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cloudtrail.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-codeartifact.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-codebuild.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-codecatalyst.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-codecommit.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-codeconnections.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-codedeploy.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-codeguru-reviewer.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-codeguru-security.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-codeguruprofiler.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-codepipeline.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-codestar-connections.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-codestar-notifications.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cognito-identity.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cognito-idp.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cognito-sync.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-comprehend.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-comprehendmedical.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-compute-optimizer.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-config.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-connect-contact-lens.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-connect.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-connectcampaigns.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-connectcampaignsv2.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-connectcases.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-connectparticipant.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-controlcatalog.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-controltower.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-core.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cost-optimization-hub.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-cur.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-customer-profiles.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-databrew.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-dataexchange.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-datapipeline.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-datasync.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-datazone.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-dax.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-deadline.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-detective.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-devicefarm.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-devops-guru.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-directconnect.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-directory-service-data.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-discovery.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-dlm.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-dms.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-docdb-elastic.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-docdb.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-drs.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ds.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-dsql.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-dynamodb.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-dynamodbstreams.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ebs.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ec2-instance-connect.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ec2.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ecr-public.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ecr.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ecs.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-eks-auth.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-eks.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-elasticache.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-elasticbeanstalk.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-elasticfilesystem.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-elasticloadbalancing.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-elasticloadbalancingv2.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-elasticmapreduce.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-elastictranscoder.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-email.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-emr-containers.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-emr-serverless.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-entityresolution.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-es.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-eventbridge.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-events.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-evidently.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-evs.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-finspace-data.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-finspace.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-firehose.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-fis.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-fms.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-forecast.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-forecastquery.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-frauddetector.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-freetier.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-fsx.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-gamelift.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-gameliftstreams.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-geo-maps.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-geo-places.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-geo-routes.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-glacier.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-globalaccelerator.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-glue.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-grafana.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-greengrass.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-greengrassv2.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-groundstation.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-guardduty.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-health.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-healthlake.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iam.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-identity-management.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-identitystore.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-imagebuilder.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-importexport.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-inspector-scan.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-inspector.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-inspector2.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-internetmonitor.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-invoicing.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iot-data.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iot-jobs-data.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iot-managed-integrations.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iot.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iot1click-devices.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iot1click-projects.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iotanalytics.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iotdeviceadvisor.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iotevents-data.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iotevents.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iotfleethub.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iotfleetwise.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iotsecuretunneling.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iotsitewise.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iotthingsgraph.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iottwinmaker.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-iotwireless.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ivs-realtime.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ivs.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ivschat.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-kafka.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-kafkaconnect.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-kendra-ranking.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-kendra.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-keyspaces.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-kinesis-video-archived-media.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-kinesis-video-media.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-kinesis-video-signaling.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-kinesis-video-webrtc-storage.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-kinesis.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-kinesisanalytics.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-kinesisanalyticsv2.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-kinesisvideo.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-kms.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-lakeformation.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-lambda.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-launch-wizard.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-lex-models.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-lex.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-lexv2-models.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-lexv2-runtime.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-license-manager-linux-subscriptions.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-license-manager-user-subscriptions.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-license-manager.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-lightsail.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-location.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-logs.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-lookoutequipment.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-lookoutmetrics.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-lookoutvision.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-m2.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-machinelearning.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-macie2.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-mailmanager.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-managedblockchain-query.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-managedblockchain.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-marketplace-agreement.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-marketplace-catalog.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-marketplace-deployment.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-marketplace-entitlement.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-marketplace-reporting.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-marketplacecommerceanalytics.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-mediaconnect.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-mediaconvert.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-medialive.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-mediapackage-vod.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-mediapackage.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-mediapackagev2.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-mediastore-data.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-mediastore.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-mediatailor.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-medical-imaging.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-memorydb.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-meteringmarketplace.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-mgn.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-migration-hub-refactor-spaces.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-migrationhub-config.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-migrationhuborchestrator.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-migrationhubstrategy.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-monitoring.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-mq.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-mturk-requester.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-mwaa.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-neptune-graph.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-neptune.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-neptunedata.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-network-firewall.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-networkflowmonitor.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-networkmanager.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-networkmonitor.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-notifications.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-notificationscontacts.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-oam.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-observabilityadmin.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-omics.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-opensearch.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-opensearchserverless.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-opsworks.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-opsworkscm.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-organizations.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-osis.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-outposts.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-panorama.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-partnercentral-selling.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-payment-cryptography-data.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-payment-cryptography.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-pca-connector-ad.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-pca-connector-scep.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-pcs.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-personalize-events.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-personalize-runtime.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-personalize.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-pi.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-pinpoint-email.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-pinpoint-sms-voice-v2.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-pinpoint.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-pipes.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-polly.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-pricing.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-proton.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-qapps.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-qbusiness.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-qconnect.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-qldb-session.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-qldb.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-queues.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-quicksight.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ram.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-rbin.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-rds-data.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-rds.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-redshift-data.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-redshift-serverless.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-redshift.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-rekognition.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-repostspace.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-resiliencehub.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-resource-explorer-2.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-resource-groups.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-resourcegroupstaggingapi.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-robomaker.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-rolesanywhere.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-route53-recovery-cluster.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-route53-recovery-control-config.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-route53-recovery-readiness.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-route53.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-route53domains.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-route53profiles.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-route53resolver.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-rum.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-s3-crt.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-s3-encryption.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-s3.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-s3control.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-s3outposts.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-s3tables.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-sagemaker-a2i-runtime.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-sagemaker-edge.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-sagemaker-featurestore-runtime.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-sagemaker-geospatial.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-sagemaker-metrics.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-sagemaker-runtime.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-sagemaker.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-savingsplans.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-scheduler.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-schemas.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-sdb.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-secretsmanager.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-security-ir.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-securityhub.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-securitylake.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-serverlessrepo.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-service-quotas.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-servicecatalog-appregistry.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-servicecatalog.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-servicediscovery.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-sesv2.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-shield.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-signer.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-simspaceweaver.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-sms-voice.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-sms.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-snow-device-management.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-snowball.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-sns.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-socialmessaging.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-sqs.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ssm-contacts.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ssm-guiconnect.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ssm-incidents.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ssm-quicksetup.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ssm-sap.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-ssm.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-sso-admin.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-sso-oidc.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-sso.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-states.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-storagegateway.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-sts.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-supplychain.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-support-app.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-support.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-swf.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-synthetics.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-taxsettings.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-text-to-speech.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-textract.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-timestream-influxdb.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-timestream-query.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-timestream-write.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-tnb.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-transcribe.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-transcribestreaming.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-transfer.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-translate.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-trustedadvisor.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-verifiedpermissions.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-voice-id.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-vpc-lattice.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-waf-regional.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-waf.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-wafv2.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-wellarchitected.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-wisdom.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-workdocs.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-worklink.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-workmail.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-workmailmessageflow.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-workspaces-thin-client.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-workspaces-web.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-workspaces.so
%attr(755,root,root) %{_libdir}/libaws-cpp-sdk-xray.so

%files devel
%defattr(644,root,root,755)
%{_includedir}/aws/AWSMigrationHub
%{_includedir}/aws/access-management
%{_includedir}/aws/accessanalyzer
%{_includedir}/aws/account
%{_includedir}/aws/acm-pca
%{_includedir}/aws/acm
%{_includedir}/aws/amp
%{_includedir}/aws/amplify
%{_includedir}/aws/amplifybackend
%{_includedir}/aws/amplifyuibuilder
%{_includedir}/aws/apigateway
%{_includedir}/aws/apigatewaymanagementapi
%{_includedir}/aws/apigatewayv2
%{_includedir}/aws/appconfig
%{_includedir}/aws/appconfigdata
%{_includedir}/aws/appfabric
%{_includedir}/aws/appflow
%{_includedir}/aws/appintegrations
%{_includedir}/aws/application-autoscaling
%{_includedir}/aws/application-insights
%{_includedir}/aws/application-signals
%{_includedir}/aws/applicationcostprofiler
%{_includedir}/aws/appmesh
%{_includedir}/aws/apprunner
%{_includedir}/aws/appstream
%{_includedir}/aws/appsync
%{_includedir}/aws/apptest
%{_includedir}/aws/arc-zonal-shift
%{_includedir}/aws/artifact
%{_includedir}/aws/athena
%{_includedir}/aws/auditmanager
%{_includedir}/aws/autoscaling-plans
%{_includedir}/aws/autoscaling
%{_includedir}/aws/awstransfer
%{_includedir}/aws/b2bi
%{_includedir}/aws/backup-gateway
%{_includedir}/aws/backup
%{_includedir}/aws/backupsearch
%{_includedir}/aws/batch
%{_includedir}/aws/bcm-data-exports
%{_includedir}/aws/bcm-pricing-calculator
%{_includedir}/aws/bedrock-agent-runtime
%{_includedir}/aws/bedrock-agent
%{_includedir}/aws/bedrock-data-automation-runtime
%{_includedir}/aws/bedrock-data-automation
%{_includedir}/aws/bedrock-runtime
%{_includedir}/aws/bedrock
%{_includedir}/aws/billing
%{_includedir}/aws/billingconductor
%{_includedir}/aws/braket
%{_includedir}/aws/budgets
%{_includedir}/aws/ce
%{_includedir}/aws/chatbot
%{_includedir}/aws/chime-sdk-identity
%{_includedir}/aws/chime-sdk-media-pipelines
%{_includedir}/aws/chime-sdk-meetings
%{_includedir}/aws/chime-sdk-messaging
%{_includedir}/aws/chime-sdk-voice
%{_includedir}/aws/chime
%{_includedir}/aws/cleanrooms
%{_includedir}/aws/cleanroomsml
%{_includedir}/aws/cloud9
%{_includedir}/aws/cloudcontrol
%{_includedir}/aws/clouddirectory
%{_includedir}/aws/cloudformation
%{_includedir}/aws/cloudfront-keyvaluestore
%{_includedir}/aws/cloudfront
%{_includedir}/aws/cloudhsm
%{_includedir}/aws/cloudhsmv2
%{_includedir}/aws/cloudsearch
%{_includedir}/aws/cloudsearchdomain
%{_includedir}/aws/cloudtrail-data
%{_includedir}/aws/cloudtrail
%{_includedir}/aws/codeartifact
%{_includedir}/aws/codebuild
%{_includedir}/aws/codecatalyst
%{_includedir}/aws/codecommit
%{_includedir}/aws/codeconnections
%{_includedir}/aws/codedeploy
%{_includedir}/aws/codeguru-reviewer
%{_includedir}/aws/codeguru-security
%{_includedir}/aws/codeguruprofiler
%{_includedir}/aws/codepipeline
%{_includedir}/aws/codestar-connections
%{_includedir}/aws/codestar-notifications
%{_includedir}/aws/cognito-identity
%{_includedir}/aws/cognito-idp
%{_includedir}/aws/cognito-sync
%{_includedir}/aws/comprehend
%{_includedir}/aws/comprehendmedical
%{_includedir}/aws/compute-optimizer
%{_includedir}/aws/config
%{_includedir}/aws/connect-contact-lens
%{_includedir}/aws/connect
%{_includedir}/aws/connectcampaigns
%{_includedir}/aws/connectcampaignsv2
%{_includedir}/aws/connectcases
%{_includedir}/aws/connectparticipant
%{_includedir}/aws/controlcatalog
%{_includedir}/aws/controltower
%{_includedir}/aws/core
%{_includedir}/aws/cost-optimization-hub
%{_includedir}/aws/cur
%{_includedir}/aws/customer-profiles
%{_includedir}/aws/databrew
%{_includedir}/aws/dataexchange
%{_includedir}/aws/datapipeline
%{_includedir}/aws/datasync
%{_includedir}/aws/datazone
%{_includedir}/aws/dax
%{_includedir}/aws/deadline
%{_includedir}/aws/detective
%{_includedir}/aws/devicefarm
%{_includedir}/aws/devops-guru
%{_includedir}/aws/directconnect
%{_includedir}/aws/directory-service-data
%{_includedir}/aws/discovery
%{_includedir}/aws/dlm
%{_includedir}/aws/dms
%{_includedir}/aws/docdb-elastic
%{_includedir}/aws/docdb
%{_includedir}/aws/drs
%{_includedir}/aws/ds
%{_includedir}/aws/dsql
%{_includedir}/aws/dynamodb
%{_includedir}/aws/dynamodbstreams
%{_includedir}/aws/ebs
%{_includedir}/aws/ec2-instance-connect
%{_includedir}/aws/ec2
%{_includedir}/aws/ecr-public
%{_includedir}/aws/ecr
%{_includedir}/aws/ecs
%{_includedir}/aws/eks-auth
%{_includedir}/aws/eks
%{_includedir}/aws/elasticache
%{_includedir}/aws/elasticbeanstalk
%{_includedir}/aws/elasticfilesystem
%{_includedir}/aws/elasticloadbalancing
%{_includedir}/aws/elasticloadbalancingv2
%{_includedir}/aws/elasticmapreduce
%{_includedir}/aws/elastictranscoder
%{_includedir}/aws/email
%{_includedir}/aws/emr-containers
%{_includedir}/aws/emr-serverless
%{_includedir}/aws/entityresolution
%{_includedir}/aws/es
%{_includedir}/aws/eventbridge
%{_includedir}/aws/events
%{_includedir}/aws/evidently
%{_includedir}/aws/evs
%{_includedir}/aws/external
%{_includedir}/aws/finspace-data
%{_includedir}/aws/finspace
%{_includedir}/aws/firehose
%{_includedir}/aws/fis
%{_includedir}/aws/fms
%{_includedir}/aws/forecast
%{_includedir}/aws/forecastquery
%{_includedir}/aws/frauddetector
%{_includedir}/aws/freetier
%{_includedir}/aws/fsx
%{_includedir}/aws/gamelift
%{_includedir}/aws/gameliftstreams
%{_includedir}/aws/geo-maps
%{_includedir}/aws/geo-places
%{_includedir}/aws/geo-routes
%{_includedir}/aws/glacier
%{_includedir}/aws/globalaccelerator
%{_includedir}/aws/glue
%{_includedir}/aws/grafana
%{_includedir}/aws/greengrass
%{_includedir}/aws/greengrassv2
%{_includedir}/aws/groundstation
%{_includedir}/aws/guardduty
%{_includedir}/aws/health
%{_includedir}/aws/healthlake
%{_includedir}/aws/iam
%{_includedir}/aws/identity-management
%{_includedir}/aws/identitystore
%{_includedir}/aws/imagebuilder
%{_includedir}/aws/importexport
%{_includedir}/aws/inspector-scan
%{_includedir}/aws/inspector
%{_includedir}/aws/inspector2
%{_includedir}/aws/internetmonitor
%{_includedir}/aws/invoicing
%{_includedir}/aws/iot-data
%{_includedir}/aws/iot-jobs-data
%{_includedir}/aws/iot-managed-integrations
%{_includedir}/aws/iot
%{_includedir}/aws/iot1click-devices
%{_includedir}/aws/iot1click-projects
%{_includedir}/aws/iotanalytics
%{_includedir}/aws/iotdeviceadvisor
%{_includedir}/aws/iotevents-data
%{_includedir}/aws/iotevents
%{_includedir}/aws/iotfleethub
%{_includedir}/aws/iotfleetwise
%{_includedir}/aws/iotsecuretunneling
%{_includedir}/aws/iotsitewise
%{_includedir}/aws/iotthingsgraph
%{_includedir}/aws/iottwinmaker
%{_includedir}/aws/iotwireless
%{_includedir}/aws/ivs-realtime
%{_includedir}/aws/ivs
%{_includedir}/aws/ivschat
%{_includedir}/aws/kafka
%{_includedir}/aws/kafkaconnect
%{_includedir}/aws/kendra-ranking
%{_includedir}/aws/kendra
%{_includedir}/aws/keyspaces
%{_includedir}/aws/kinesis-video-archived-media
%{_includedir}/aws/kinesis-video-media
%{_includedir}/aws/kinesis-video-signaling
%{_includedir}/aws/kinesis-video-webrtc-storage
%{_includedir}/aws/kinesis
%{_includedir}/aws/kinesisanalytics
%{_includedir}/aws/kinesisanalyticsv2
%{_includedir}/aws/kinesisvideo
%{_includedir}/aws/kms
%{_includedir}/aws/lakeformation
%{_includedir}/aws/lambda
%{_includedir}/aws/launch-wizard
%{_includedir}/aws/lex-models
%{_includedir}/aws/lex
%{_includedir}/aws/lexv2-models
%{_includedir}/aws/lexv2-runtime
%{_includedir}/aws/license-manager-linux-subscriptions
%{_includedir}/aws/license-manager-user-subscriptions
%{_includedir}/aws/license-manager
%{_includedir}/aws/lightsail
%{_includedir}/aws/location
%{_includedir}/aws/logs
%{_includedir}/aws/lookoutequipment
%{_includedir}/aws/lookoutmetrics
%{_includedir}/aws/lookoutvision
%{_includedir}/aws/m2
%{_includedir}/aws/machinelearning
%{_includedir}/aws/macie2
%{_includedir}/aws/mailmanager
%{_includedir}/aws/managedblockchain-query
%{_includedir}/aws/managedblockchain
%{_includedir}/aws/marketplace-agreement
%{_includedir}/aws/marketplace-catalog
%{_includedir}/aws/marketplace-deployment
%{_includedir}/aws/marketplace-entitlement
%{_includedir}/aws/marketplace-reporting
%{_includedir}/aws/marketplacecommerceanalytics
%{_includedir}/aws/mediaconnect
%{_includedir}/aws/mediaconvert
%{_includedir}/aws/medialive
%{_includedir}/aws/mediapackage-vod
%{_includedir}/aws/mediapackage
%{_includedir}/aws/mediapackagev2
%{_includedir}/aws/mediastore-data
%{_includedir}/aws/mediastore
%{_includedir}/aws/mediatailor
%{_includedir}/aws/medical-imaging
%{_includedir}/aws/memorydb
%{_includedir}/aws/meteringmarketplace
%{_includedir}/aws/mgn
%{_includedir}/aws/migration-hub-refactor-spaces
%{_includedir}/aws/migrationhub-config
%{_includedir}/aws/migrationhuborchestrator
%{_includedir}/aws/migrationhubstrategy
%{_includedir}/aws/monitoring
%{_includedir}/aws/mq
%{_includedir}/aws/mturk-requester
%{_includedir}/aws/mwaa
%{_includedir}/aws/neptune-graph
%{_includedir}/aws/neptune
%{_includedir}/aws/neptunedata
%{_includedir}/aws/network-firewall
%{_includedir}/aws/networkflowmonitor
%{_includedir}/aws/networkmanager
%{_includedir}/aws/networkmonitor
%{_includedir}/aws/notifications
%{_includedir}/aws/notificationscontacts
%{_includedir}/aws/oam
%{_includedir}/aws/observabilityadmin
%{_includedir}/aws/omics
%{_includedir}/aws/opensearch
%{_includedir}/aws/opensearchserverless
%{_includedir}/aws/opsworks
%{_includedir}/aws/opsworkscm
%{_includedir}/aws/organizations
%{_includedir}/aws/osis
%{_includedir}/aws/outposts
%{_includedir}/aws/panorama
%{_includedir}/aws/partnercentral-selling
%{_includedir}/aws/payment-cryptography-data
%{_includedir}/aws/payment-cryptography
%{_includedir}/aws/pca-connector-ad
%{_includedir}/aws/pca-connector-scep
%{_includedir}/aws/pcs
%{_includedir}/aws/personalize-events
%{_includedir}/aws/personalize-runtime
%{_includedir}/aws/personalize
%{_includedir}/aws/pi
%{_includedir}/aws/pinpoint-email
%{_includedir}/aws/pinpoint-sms-voice-v2
%{_includedir}/aws/pinpoint
%{_includedir}/aws/pipes
%{_includedir}/aws/polly
%{_includedir}/aws/pricing
%{_includedir}/aws/proton
%{_includedir}/aws/qapps
%{_includedir}/aws/qbusiness
%{_includedir}/aws/qconnect
%{_includedir}/aws/qldb-session
%{_includedir}/aws/qldb
%{_includedir}/aws/queues
%{_includedir}/aws/quicksight
%{_includedir}/aws/ram
%{_includedir}/aws/rbin
%{_includedir}/aws/rds-data
%{_includedir}/aws/rds
%{_includedir}/aws/redshift-data
%{_includedir}/aws/redshift-serverless
%{_includedir}/aws/redshift
%{_includedir}/aws/rekognition
%{_includedir}/aws/repostspace
%{_includedir}/aws/resiliencehub
%{_includedir}/aws/resource-explorer-2
%{_includedir}/aws/resource-groups
%{_includedir}/aws/resourcegroupstaggingapi
%{_includedir}/aws/robomaker
%{_includedir}/aws/rolesanywhere
%{_includedir}/aws/route53-recovery-cluster
%{_includedir}/aws/route53-recovery-control-config
%{_includedir}/aws/route53-recovery-readiness
%{_includedir}/aws/route53
%{_includedir}/aws/route53domains
%{_includedir}/aws/route53profiles
%{_includedir}/aws/route53resolver
%{_includedir}/aws/rum
%{_includedir}/aws/s3-crt
%{_includedir}/aws/s3-encryption
%{_includedir}/aws/s3
%{_includedir}/aws/s3control
%{_includedir}/aws/s3outposts
%{_includedir}/aws/s3tables
%{_includedir}/aws/sagemaker-a2i-runtime
%{_includedir}/aws/sagemaker-edge
%{_includedir}/aws/sagemaker-featurestore-runtime
%{_includedir}/aws/sagemaker-geospatial
%{_includedir}/aws/sagemaker-metrics
%{_includedir}/aws/sagemaker-runtime
%{_includedir}/aws/sagemaker
%{_includedir}/aws/savingsplans
%{_includedir}/aws/scheduler
%{_includedir}/aws/schemas
%{_includedir}/aws/sdb
%{_includedir}/aws/secretsmanager
%{_includedir}/aws/security-ir
%{_includedir}/aws/securityhub
%{_includedir}/aws/securitylake
%{_includedir}/aws/serverlessrepo
%{_includedir}/aws/service-quotas
%{_includedir}/aws/servicecatalog-appregistry
%{_includedir}/aws/servicecatalog
%{_includedir}/aws/servicediscovery
%{_includedir}/aws/sesv2
%{_includedir}/aws/shield
%{_includedir}/aws/signer
%{_includedir}/aws/simspaceweaver
%{_includedir}/aws/sms-voice
%{_includedir}/aws/sms
%{_includedir}/aws/snow-device-management
%{_includedir}/aws/snowball
%{_includedir}/aws/sns
%{_includedir}/aws/socialmessaging
%{_includedir}/aws/sqs
%{_includedir}/aws/ssm-contacts
%{_includedir}/aws/ssm-guiconnect
%{_includedir}/aws/ssm-incidents
%{_includedir}/aws/ssm-quicksetup
%{_includedir}/aws/ssm-sap
%{_includedir}/aws/ssm
%{_includedir}/aws/sso-admin
%{_includedir}/aws/sso-oidc
%{_includedir}/aws/sso
%{_includedir}/aws/states
%{_includedir}/aws/storagegateway
%{_includedir}/aws/sts
%{_includedir}/aws/supplychain
%{_includedir}/aws/support-app
%{_includedir}/aws/support
%{_includedir}/aws/swf
%{_includedir}/aws/synthetics
%{_includedir}/aws/taxsettings
%{_includedir}/aws/testing/mocks
%{_includedir}/aws/testing/platform
%{_includedir}/aws/testing/utils
%{_includedir}/aws/testing/AwsCppSdkGTestSuite.h
%{_includedir}/aws/testing/AwsProtocolTestHelpers.h
%{_includedir}/aws/testing/AwsTestHelpers.h
%{_includedir}/aws/testing/MemoryTesting.h
%{_includedir}/aws/testing/ProxyConfig.h
%{_includedir}/aws/testing/TestingEnvironment.h
%{_includedir}/aws/testing/Testing_EXPORTS.h
%{_includedir}/aws/text-to-speech
%{_includedir}/aws/textract
%{_includedir}/aws/timestream-influxdb
%{_includedir}/aws/timestream-query
%{_includedir}/aws/timestream-write
%{_includedir}/aws/tnb
%{_includedir}/aws/transcribe
%{_includedir}/aws/transcribestreaming
%{_includedir}/aws/transfer
%{_includedir}/aws/translate
%{_includedir}/aws/trustedadvisor
%{_includedir}/aws/verifiedpermissions
%{_includedir}/aws/voice-id
%{_includedir}/aws/vpc-lattice
%{_includedir}/aws/waf-regional
%{_includedir}/aws/waf
%{_includedir}/aws/wafv2
%{_includedir}/aws/wellarchitected
%{_includedir}/aws/wisdom
%{_includedir}/aws/workdocs
%{_includedir}/aws/worklink
%{_includedir}/aws/workmail
%{_includedir}/aws/workmailmessageflow
%{_includedir}/aws/workspaces-thin-client
%{_includedir}/aws/workspaces-web
%{_includedir}/aws/workspaces
%{_includedir}/aws/xray
%{_includedir}/smithy
%{_libdir}/cmake/AWSSDK
%{_libdir}/cmake/aws-cpp-sdk-AWSMigrationHub
%{_libdir}/cmake/aws-cpp-sdk-access-management
%{_libdir}/cmake/aws-cpp-sdk-accessanalyzer
%{_libdir}/cmake/aws-cpp-sdk-account
%{_libdir}/cmake/aws-cpp-sdk-acm-pca
%{_libdir}/cmake/aws-cpp-sdk-acm
%{_libdir}/cmake/aws-cpp-sdk-amp
%{_libdir}/cmake/aws-cpp-sdk-amplify
%{_libdir}/cmake/aws-cpp-sdk-amplifybackend
%{_libdir}/cmake/aws-cpp-sdk-amplifyuibuilder
%{_libdir}/cmake/aws-cpp-sdk-apigateway
%{_libdir}/cmake/aws-cpp-sdk-apigatewaymanagementapi
%{_libdir}/cmake/aws-cpp-sdk-apigatewayv2
%{_libdir}/cmake/aws-cpp-sdk-appconfig
%{_libdir}/cmake/aws-cpp-sdk-appconfigdata
%{_libdir}/cmake/aws-cpp-sdk-appfabric
%{_libdir}/cmake/aws-cpp-sdk-appflow
%{_libdir}/cmake/aws-cpp-sdk-appintegrations
%{_libdir}/cmake/aws-cpp-sdk-application-autoscaling
%{_libdir}/cmake/aws-cpp-sdk-application-insights
%{_libdir}/cmake/aws-cpp-sdk-application-signals
%{_libdir}/cmake/aws-cpp-sdk-applicationcostprofiler
%{_libdir}/cmake/aws-cpp-sdk-appmesh
%{_libdir}/cmake/aws-cpp-sdk-apprunner
%{_libdir}/cmake/aws-cpp-sdk-appstream
%{_libdir}/cmake/aws-cpp-sdk-appsync
%{_libdir}/cmake/aws-cpp-sdk-apptest
%{_libdir}/cmake/aws-cpp-sdk-arc-zonal-shift
%{_libdir}/cmake/aws-cpp-sdk-artifact
%{_libdir}/cmake/aws-cpp-sdk-athena
%{_libdir}/cmake/aws-cpp-sdk-auditmanager
%{_libdir}/cmake/aws-cpp-sdk-autoscaling-plans
%{_libdir}/cmake/aws-cpp-sdk-autoscaling
%{_libdir}/cmake/aws-cpp-sdk-awstransfer
%{_libdir}/cmake/aws-cpp-sdk-b2bi
%{_libdir}/cmake/aws-cpp-sdk-backup-gateway
%{_libdir}/cmake/aws-cpp-sdk-backup
%{_libdir}/cmake/aws-cpp-sdk-backupsearch
%{_libdir}/cmake/aws-cpp-sdk-batch
%{_libdir}/cmake/aws-cpp-sdk-bcm-data-exports
%{_libdir}/cmake/aws-cpp-sdk-bcm-pricing-calculator
%{_libdir}/cmake/aws-cpp-sdk-bedrock-agent-runtime
%{_libdir}/cmake/aws-cpp-sdk-bedrock-agent
%{_libdir}/cmake/aws-cpp-sdk-bedrock-data-automation-runtime
%{_libdir}/cmake/aws-cpp-sdk-bedrock-data-automation
%{_libdir}/cmake/aws-cpp-sdk-bedrock-runtime
%{_libdir}/cmake/aws-cpp-sdk-bedrock
%{_libdir}/cmake/aws-cpp-sdk-billing
%{_libdir}/cmake/aws-cpp-sdk-billingconductor
%{_libdir}/cmake/aws-cpp-sdk-braket
%{_libdir}/cmake/aws-cpp-sdk-budgets
%{_libdir}/cmake/aws-cpp-sdk-ce
%{_libdir}/cmake/aws-cpp-sdk-chatbot
%{_libdir}/cmake/aws-cpp-sdk-chime-sdk-identity
%{_libdir}/cmake/aws-cpp-sdk-chime-sdk-media-pipelines
%{_libdir}/cmake/aws-cpp-sdk-chime-sdk-meetings
%{_libdir}/cmake/aws-cpp-sdk-chime-sdk-messaging
%{_libdir}/cmake/aws-cpp-sdk-chime-sdk-voice
%{_libdir}/cmake/aws-cpp-sdk-chime
%{_libdir}/cmake/aws-cpp-sdk-cleanrooms
%{_libdir}/cmake/aws-cpp-sdk-cleanroomsml
%{_libdir}/cmake/aws-cpp-sdk-cloud9
%{_libdir}/cmake/aws-cpp-sdk-cloudcontrol
%{_libdir}/cmake/aws-cpp-sdk-clouddirectory
%{_libdir}/cmake/aws-cpp-sdk-cloudformation
%{_libdir}/cmake/aws-cpp-sdk-cloudfront-keyvaluestore
%{_libdir}/cmake/aws-cpp-sdk-cloudfront
%{_libdir}/cmake/aws-cpp-sdk-cloudhsm
%{_libdir}/cmake/aws-cpp-sdk-cloudhsmv2
%{_libdir}/cmake/aws-cpp-sdk-cloudsearch
%{_libdir}/cmake/aws-cpp-sdk-cloudsearchdomain
%{_libdir}/cmake/aws-cpp-sdk-cloudtrail-data
%{_libdir}/cmake/aws-cpp-sdk-cloudtrail
%{_libdir}/cmake/aws-cpp-sdk-codeartifact
%{_libdir}/cmake/aws-cpp-sdk-codebuild
%{_libdir}/cmake/aws-cpp-sdk-codecatalyst
%{_libdir}/cmake/aws-cpp-sdk-codecommit
%{_libdir}/cmake/aws-cpp-sdk-codeconnections
%{_libdir}/cmake/aws-cpp-sdk-codedeploy
%{_libdir}/cmake/aws-cpp-sdk-codeguru-reviewer
%{_libdir}/cmake/aws-cpp-sdk-codeguru-security
%{_libdir}/cmake/aws-cpp-sdk-codeguruprofiler
%{_libdir}/cmake/aws-cpp-sdk-codepipeline
%{_libdir}/cmake/aws-cpp-sdk-codestar-connections
%{_libdir}/cmake/aws-cpp-sdk-codestar-notifications
%{_libdir}/cmake/aws-cpp-sdk-cognito-identity
%{_libdir}/cmake/aws-cpp-sdk-cognito-idp
%{_libdir}/cmake/aws-cpp-sdk-cognito-sync
%{_libdir}/cmake/aws-cpp-sdk-comprehend
%{_libdir}/cmake/aws-cpp-sdk-comprehendmedical
%{_libdir}/cmake/aws-cpp-sdk-compute-optimizer
%{_libdir}/cmake/aws-cpp-sdk-config
%{_libdir}/cmake/aws-cpp-sdk-connect-contact-lens
%{_libdir}/cmake/aws-cpp-sdk-connect
%{_libdir}/cmake/aws-cpp-sdk-connectcampaigns
%{_libdir}/cmake/aws-cpp-sdk-connectcampaignsv2
%{_libdir}/cmake/aws-cpp-sdk-connectcases
%{_libdir}/cmake/aws-cpp-sdk-connectparticipant
%{_libdir}/cmake/aws-cpp-sdk-controlcatalog
%{_libdir}/cmake/aws-cpp-sdk-controltower
%{_libdir}/cmake/aws-cpp-sdk-core
%{_libdir}/cmake/aws-cpp-sdk-cost-optimization-hub
%{_libdir}/cmake/aws-cpp-sdk-cur
%{_libdir}/cmake/aws-cpp-sdk-customer-profiles
%{_libdir}/cmake/aws-cpp-sdk-databrew
%{_libdir}/cmake/aws-cpp-sdk-dataexchange
%{_libdir}/cmake/aws-cpp-sdk-datapipeline
%{_libdir}/cmake/aws-cpp-sdk-datasync
%{_libdir}/cmake/aws-cpp-sdk-datazone
%{_libdir}/cmake/aws-cpp-sdk-dax
%{_libdir}/cmake/aws-cpp-sdk-deadline
%{_libdir}/cmake/aws-cpp-sdk-detective
%{_libdir}/cmake/aws-cpp-sdk-devicefarm
%{_libdir}/cmake/aws-cpp-sdk-devops-guru
%{_libdir}/cmake/aws-cpp-sdk-directconnect
%{_libdir}/cmake/aws-cpp-sdk-directory-service-data
%{_libdir}/cmake/aws-cpp-sdk-discovery
%{_libdir}/cmake/aws-cpp-sdk-dlm
%{_libdir}/cmake/aws-cpp-sdk-dms
%{_libdir}/cmake/aws-cpp-sdk-docdb-elastic
%{_libdir}/cmake/aws-cpp-sdk-docdb
%{_libdir}/cmake/aws-cpp-sdk-drs
%{_libdir}/cmake/aws-cpp-sdk-ds
%{_libdir}/cmake/aws-cpp-sdk-dsql
%{_libdir}/cmake/aws-cpp-sdk-dynamodb
%{_libdir}/cmake/aws-cpp-sdk-dynamodbstreams
%{_libdir}/cmake/aws-cpp-sdk-ebs
%{_libdir}/cmake/aws-cpp-sdk-ec2-instance-connect
%{_libdir}/cmake/aws-cpp-sdk-ec2
%{_libdir}/cmake/aws-cpp-sdk-ecr-public
%{_libdir}/cmake/aws-cpp-sdk-ecr
%{_libdir}/cmake/aws-cpp-sdk-ecs
%{_libdir}/cmake/aws-cpp-sdk-eks-auth
%{_libdir}/cmake/aws-cpp-sdk-eks
%{_libdir}/cmake/aws-cpp-sdk-elasticache
%{_libdir}/cmake/aws-cpp-sdk-elasticbeanstalk
%{_libdir}/cmake/aws-cpp-sdk-elasticfilesystem
%{_libdir}/cmake/aws-cpp-sdk-elasticloadbalancing
%{_libdir}/cmake/aws-cpp-sdk-elasticloadbalancingv2
%{_libdir}/cmake/aws-cpp-sdk-elasticmapreduce
%{_libdir}/cmake/aws-cpp-sdk-elastictranscoder
%{_libdir}/cmake/aws-cpp-sdk-email
%{_libdir}/cmake/aws-cpp-sdk-emr-containers
%{_libdir}/cmake/aws-cpp-sdk-emr-serverless
%{_libdir}/cmake/aws-cpp-sdk-entityresolution
%{_libdir}/cmake/aws-cpp-sdk-es
%{_libdir}/cmake/aws-cpp-sdk-eventbridge
%{_libdir}/cmake/aws-cpp-sdk-events
%{_libdir}/cmake/aws-cpp-sdk-evidently
%{_libdir}/cmake/aws-cpp-sdk-evs
%{_libdir}/cmake/aws-cpp-sdk-finspace-data
%{_libdir}/cmake/aws-cpp-sdk-finspace
%{_libdir}/cmake/aws-cpp-sdk-firehose
%{_libdir}/cmake/aws-cpp-sdk-fis
%{_libdir}/cmake/aws-cpp-sdk-fms
%{_libdir}/cmake/aws-cpp-sdk-forecast
%{_libdir}/cmake/aws-cpp-sdk-forecastquery
%{_libdir}/cmake/aws-cpp-sdk-frauddetector
%{_libdir}/cmake/aws-cpp-sdk-freetier
%{_libdir}/cmake/aws-cpp-sdk-fsx
%{_libdir}/cmake/aws-cpp-sdk-gamelift
%{_libdir}/cmake/aws-cpp-sdk-gameliftstreams
%{_libdir}/cmake/aws-cpp-sdk-geo-maps
%{_libdir}/cmake/aws-cpp-sdk-geo-places
%{_libdir}/cmake/aws-cpp-sdk-geo-routes
%{_libdir}/cmake/aws-cpp-sdk-glacier
%{_libdir}/cmake/aws-cpp-sdk-globalaccelerator
%{_libdir}/cmake/aws-cpp-sdk-glue
%{_libdir}/cmake/aws-cpp-sdk-grafana
%{_libdir}/cmake/aws-cpp-sdk-greengrass
%{_libdir}/cmake/aws-cpp-sdk-greengrassv2
%{_libdir}/cmake/aws-cpp-sdk-groundstation
%{_libdir}/cmake/aws-cpp-sdk-guardduty
%{_libdir}/cmake/aws-cpp-sdk-health
%{_libdir}/cmake/aws-cpp-sdk-healthlake
%{_libdir}/cmake/aws-cpp-sdk-iam
%{_libdir}/cmake/aws-cpp-sdk-identity-management
%{_libdir}/cmake/aws-cpp-sdk-identitystore
%{_libdir}/cmake/aws-cpp-sdk-imagebuilder
%{_libdir}/cmake/aws-cpp-sdk-importexport
%{_libdir}/cmake/aws-cpp-sdk-inspector-scan
%{_libdir}/cmake/aws-cpp-sdk-inspector
%{_libdir}/cmake/aws-cpp-sdk-inspector2
%{_libdir}/cmake/aws-cpp-sdk-internetmonitor
%{_libdir}/cmake/aws-cpp-sdk-invoicing
%{_libdir}/cmake/aws-cpp-sdk-iot-data
%{_libdir}/cmake/aws-cpp-sdk-iot-jobs-data
%{_libdir}/cmake/aws-cpp-sdk-iot-managed-integrations
%{_libdir}/cmake/aws-cpp-sdk-iot
%{_libdir}/cmake/aws-cpp-sdk-iot1click-devices
%{_libdir}/cmake/aws-cpp-sdk-iot1click-projects
%{_libdir}/cmake/aws-cpp-sdk-iotanalytics
%{_libdir}/cmake/aws-cpp-sdk-iotdeviceadvisor
%{_libdir}/cmake/aws-cpp-sdk-iotevents-data
%{_libdir}/cmake/aws-cpp-sdk-iotevents
%{_libdir}/cmake/aws-cpp-sdk-iotfleethub
%{_libdir}/cmake/aws-cpp-sdk-iotfleetwise
%{_libdir}/cmake/aws-cpp-sdk-iotsecuretunneling
%{_libdir}/cmake/aws-cpp-sdk-iotsitewise
%{_libdir}/cmake/aws-cpp-sdk-iotthingsgraph
%{_libdir}/cmake/aws-cpp-sdk-iottwinmaker
%{_libdir}/cmake/aws-cpp-sdk-iotwireless
%{_libdir}/cmake/aws-cpp-sdk-ivs-realtime
%{_libdir}/cmake/aws-cpp-sdk-ivs
%{_libdir}/cmake/aws-cpp-sdk-ivschat
%{_libdir}/cmake/aws-cpp-sdk-kafka
%{_libdir}/cmake/aws-cpp-sdk-kafkaconnect
%{_libdir}/cmake/aws-cpp-sdk-kendra-ranking
%{_libdir}/cmake/aws-cpp-sdk-kendra
%{_libdir}/cmake/aws-cpp-sdk-keyspaces
%{_libdir}/cmake/aws-cpp-sdk-kinesis-video-archived-media
%{_libdir}/cmake/aws-cpp-sdk-kinesis-video-media
%{_libdir}/cmake/aws-cpp-sdk-kinesis-video-signaling
%{_libdir}/cmake/aws-cpp-sdk-kinesis-video-webrtc-storage
%{_libdir}/cmake/aws-cpp-sdk-kinesis
%{_libdir}/cmake/aws-cpp-sdk-kinesisanalytics
%{_libdir}/cmake/aws-cpp-sdk-kinesisanalyticsv2
%{_libdir}/cmake/aws-cpp-sdk-kinesisvideo
%{_libdir}/cmake/aws-cpp-sdk-kms
%{_libdir}/cmake/aws-cpp-sdk-lakeformation
%{_libdir}/cmake/aws-cpp-sdk-lambda
%{_libdir}/cmake/aws-cpp-sdk-launch-wizard
%{_libdir}/cmake/aws-cpp-sdk-lex-models
%{_libdir}/cmake/aws-cpp-sdk-lex
%{_libdir}/cmake/aws-cpp-sdk-lexv2-models
%{_libdir}/cmake/aws-cpp-sdk-lexv2-runtime
%{_libdir}/cmake/aws-cpp-sdk-license-manager-linux-subscriptions
%{_libdir}/cmake/aws-cpp-sdk-license-manager-user-subscriptions
%{_libdir}/cmake/aws-cpp-sdk-license-manager
%{_libdir}/cmake/aws-cpp-sdk-lightsail
%{_libdir}/cmake/aws-cpp-sdk-location
%{_libdir}/cmake/aws-cpp-sdk-logs
%{_libdir}/cmake/aws-cpp-sdk-lookoutequipment
%{_libdir}/cmake/aws-cpp-sdk-lookoutmetrics
%{_libdir}/cmake/aws-cpp-sdk-lookoutvision
%{_libdir}/cmake/aws-cpp-sdk-m2
%{_libdir}/cmake/aws-cpp-sdk-machinelearning
%{_libdir}/cmake/aws-cpp-sdk-macie2
%{_libdir}/cmake/aws-cpp-sdk-mailmanager
%{_libdir}/cmake/aws-cpp-sdk-managedblockchain-query
%{_libdir}/cmake/aws-cpp-sdk-managedblockchain
%{_libdir}/cmake/aws-cpp-sdk-marketplace-agreement
%{_libdir}/cmake/aws-cpp-sdk-marketplace-catalog
%{_libdir}/cmake/aws-cpp-sdk-marketplace-deployment
%{_libdir}/cmake/aws-cpp-sdk-marketplace-entitlement
%{_libdir}/cmake/aws-cpp-sdk-marketplace-reporting
%{_libdir}/cmake/aws-cpp-sdk-marketplacecommerceanalytics
%{_libdir}/cmake/aws-cpp-sdk-mediaconnect
%{_libdir}/cmake/aws-cpp-sdk-mediaconvert
%{_libdir}/cmake/aws-cpp-sdk-medialive
%{_libdir}/cmake/aws-cpp-sdk-mediapackage-vod
%{_libdir}/cmake/aws-cpp-sdk-mediapackage
%{_libdir}/cmake/aws-cpp-sdk-mediapackagev2
%{_libdir}/cmake/aws-cpp-sdk-mediastore-data
%{_libdir}/cmake/aws-cpp-sdk-mediastore
%{_libdir}/cmake/aws-cpp-sdk-mediatailor
%{_libdir}/cmake/aws-cpp-sdk-medical-imaging
%{_libdir}/cmake/aws-cpp-sdk-memorydb
%{_libdir}/cmake/aws-cpp-sdk-meteringmarketplace
%{_libdir}/cmake/aws-cpp-sdk-mgn
%{_libdir}/cmake/aws-cpp-sdk-migration-hub-refactor-spaces
%{_libdir}/cmake/aws-cpp-sdk-migrationhub-config
%{_libdir}/cmake/aws-cpp-sdk-migrationhuborchestrator
%{_libdir}/cmake/aws-cpp-sdk-migrationhubstrategy
%{_libdir}/cmake/aws-cpp-sdk-monitoring
%{_libdir}/cmake/aws-cpp-sdk-mq
%{_libdir}/cmake/aws-cpp-sdk-mturk-requester
%{_libdir}/cmake/aws-cpp-sdk-mwaa
%{_libdir}/cmake/aws-cpp-sdk-neptune-graph
%{_libdir}/cmake/aws-cpp-sdk-neptune
%{_libdir}/cmake/aws-cpp-sdk-neptunedata
%{_libdir}/cmake/aws-cpp-sdk-network-firewall
%{_libdir}/cmake/aws-cpp-sdk-networkflowmonitor
%{_libdir}/cmake/aws-cpp-sdk-networkmanager
%{_libdir}/cmake/aws-cpp-sdk-networkmonitor
%{_libdir}/cmake/aws-cpp-sdk-notifications
%{_libdir}/cmake/aws-cpp-sdk-notificationscontacts
%{_libdir}/cmake/aws-cpp-sdk-oam
%{_libdir}/cmake/aws-cpp-sdk-observabilityadmin
%{_libdir}/cmake/aws-cpp-sdk-omics
%{_libdir}/cmake/aws-cpp-sdk-opensearch
%{_libdir}/cmake/aws-cpp-sdk-opensearchserverless
%{_libdir}/cmake/aws-cpp-sdk-opsworks
%{_libdir}/cmake/aws-cpp-sdk-opsworkscm
%{_libdir}/cmake/aws-cpp-sdk-organizations
%{_libdir}/cmake/aws-cpp-sdk-osis
%{_libdir}/cmake/aws-cpp-sdk-outposts
%{_libdir}/cmake/aws-cpp-sdk-panorama
%{_libdir}/cmake/aws-cpp-sdk-partnercentral-selling
%{_libdir}/cmake/aws-cpp-sdk-payment-cryptography-data
%{_libdir}/cmake/aws-cpp-sdk-payment-cryptography
%{_libdir}/cmake/aws-cpp-sdk-pca-connector-ad
%{_libdir}/cmake/aws-cpp-sdk-pca-connector-scep
%{_libdir}/cmake/aws-cpp-sdk-pcs
%{_libdir}/cmake/aws-cpp-sdk-personalize-events
%{_libdir}/cmake/aws-cpp-sdk-personalize-runtime
%{_libdir}/cmake/aws-cpp-sdk-personalize
%{_libdir}/cmake/aws-cpp-sdk-pi
%{_libdir}/cmake/aws-cpp-sdk-pinpoint-email
%{_libdir}/cmake/aws-cpp-sdk-pinpoint-sms-voice-v2
%{_libdir}/cmake/aws-cpp-sdk-pinpoint
%{_libdir}/cmake/aws-cpp-sdk-pipes
%{_libdir}/cmake/aws-cpp-sdk-polly
%{_libdir}/cmake/aws-cpp-sdk-pricing
%{_libdir}/cmake/aws-cpp-sdk-proton
%{_libdir}/cmake/aws-cpp-sdk-qapps
%{_libdir}/cmake/aws-cpp-sdk-qbusiness
%{_libdir}/cmake/aws-cpp-sdk-qconnect
%{_libdir}/cmake/aws-cpp-sdk-qldb-session
%{_libdir}/cmake/aws-cpp-sdk-qldb
%{_libdir}/cmake/aws-cpp-sdk-queues
%{_libdir}/cmake/aws-cpp-sdk-quicksight
%{_libdir}/cmake/aws-cpp-sdk-ram
%{_libdir}/cmake/aws-cpp-sdk-rbin
%{_libdir}/cmake/aws-cpp-sdk-rds-data
%{_libdir}/cmake/aws-cpp-sdk-rds
%{_libdir}/cmake/aws-cpp-sdk-redshift-data
%{_libdir}/cmake/aws-cpp-sdk-redshift-serverless
%{_libdir}/cmake/aws-cpp-sdk-redshift
%{_libdir}/cmake/aws-cpp-sdk-rekognition
%{_libdir}/cmake/aws-cpp-sdk-repostspace
%{_libdir}/cmake/aws-cpp-sdk-resiliencehub
%{_libdir}/cmake/aws-cpp-sdk-resource-explorer-2
%{_libdir}/cmake/aws-cpp-sdk-resource-groups
%{_libdir}/cmake/aws-cpp-sdk-resourcegroupstaggingapi
%{_libdir}/cmake/aws-cpp-sdk-robomaker
%{_libdir}/cmake/aws-cpp-sdk-rolesanywhere
%{_libdir}/cmake/aws-cpp-sdk-route53-recovery-cluster
%{_libdir}/cmake/aws-cpp-sdk-route53-recovery-control-config
%{_libdir}/cmake/aws-cpp-sdk-route53-recovery-readiness
%{_libdir}/cmake/aws-cpp-sdk-route53
%{_libdir}/cmake/aws-cpp-sdk-route53domains
%{_libdir}/cmake/aws-cpp-sdk-route53profiles
%{_libdir}/cmake/aws-cpp-sdk-route53resolver
%{_libdir}/cmake/aws-cpp-sdk-rum
%{_libdir}/cmake/aws-cpp-sdk-s3-crt
%{_libdir}/cmake/aws-cpp-sdk-s3-encryption
%{_libdir}/cmake/aws-cpp-sdk-s3
%{_libdir}/cmake/aws-cpp-sdk-s3control
%{_libdir}/cmake/aws-cpp-sdk-s3outposts
%{_libdir}/cmake/aws-cpp-sdk-s3tables
%{_libdir}/cmake/aws-cpp-sdk-sagemaker-a2i-runtime
%{_libdir}/cmake/aws-cpp-sdk-sagemaker-edge
%{_libdir}/cmake/aws-cpp-sdk-sagemaker-featurestore-runtime
%{_libdir}/cmake/aws-cpp-sdk-sagemaker-geospatial
%{_libdir}/cmake/aws-cpp-sdk-sagemaker-metrics
%{_libdir}/cmake/aws-cpp-sdk-sagemaker-runtime
%{_libdir}/cmake/aws-cpp-sdk-sagemaker
%{_libdir}/cmake/aws-cpp-sdk-savingsplans
%{_libdir}/cmake/aws-cpp-sdk-scheduler
%{_libdir}/cmake/aws-cpp-sdk-schemas
%{_libdir}/cmake/aws-cpp-sdk-sdb
%{_libdir}/cmake/aws-cpp-sdk-secretsmanager
%{_libdir}/cmake/aws-cpp-sdk-security-ir
%{_libdir}/cmake/aws-cpp-sdk-securityhub
%{_libdir}/cmake/aws-cpp-sdk-securitylake
%{_libdir}/cmake/aws-cpp-sdk-serverlessrepo
%{_libdir}/cmake/aws-cpp-sdk-service-quotas
%{_libdir}/cmake/aws-cpp-sdk-servicecatalog-appregistry
%{_libdir}/cmake/aws-cpp-sdk-servicecatalog
%{_libdir}/cmake/aws-cpp-sdk-servicediscovery
%{_libdir}/cmake/aws-cpp-sdk-sesv2
%{_libdir}/cmake/aws-cpp-sdk-shield
%{_libdir}/cmake/aws-cpp-sdk-signer
%{_libdir}/cmake/aws-cpp-sdk-simspaceweaver
%{_libdir}/cmake/aws-cpp-sdk-sms-voice
%{_libdir}/cmake/aws-cpp-sdk-sms
%{_libdir}/cmake/aws-cpp-sdk-snow-device-management
%{_libdir}/cmake/aws-cpp-sdk-snowball
%{_libdir}/cmake/aws-cpp-sdk-sns
%{_libdir}/cmake/aws-cpp-sdk-socialmessaging
%{_libdir}/cmake/aws-cpp-sdk-sqs
%{_libdir}/cmake/aws-cpp-sdk-ssm-contacts
%{_libdir}/cmake/aws-cpp-sdk-ssm-guiconnect
%{_libdir}/cmake/aws-cpp-sdk-ssm-incidents
%{_libdir}/cmake/aws-cpp-sdk-ssm-quicksetup
%{_libdir}/cmake/aws-cpp-sdk-ssm-sap
%{_libdir}/cmake/aws-cpp-sdk-ssm
%{_libdir}/cmake/aws-cpp-sdk-sso-admin
%{_libdir}/cmake/aws-cpp-sdk-sso-oidc
%{_libdir}/cmake/aws-cpp-sdk-sso
%{_libdir}/cmake/aws-cpp-sdk-states
%{_libdir}/cmake/aws-cpp-sdk-storagegateway
%{_libdir}/cmake/aws-cpp-sdk-sts
%{_libdir}/cmake/aws-cpp-sdk-supplychain
%{_libdir}/cmake/aws-cpp-sdk-support-app
%{_libdir}/cmake/aws-cpp-sdk-support
%{_libdir}/cmake/aws-cpp-sdk-swf
%{_libdir}/cmake/aws-cpp-sdk-synthetics
%{_libdir}/cmake/aws-cpp-sdk-taxsettings
%{_libdir}/cmake/aws-cpp-sdk-text-to-speech
%{_libdir}/cmake/aws-cpp-sdk-textract
%{_libdir}/cmake/aws-cpp-sdk-timestream-influxdb
%{_libdir}/cmake/aws-cpp-sdk-timestream-query
%{_libdir}/cmake/aws-cpp-sdk-timestream-write
%{_libdir}/cmake/aws-cpp-sdk-tnb
%{_libdir}/cmake/aws-cpp-sdk-transcribe
%{_libdir}/cmake/aws-cpp-sdk-transcribestreaming
%{_libdir}/cmake/aws-cpp-sdk-transfer
%{_libdir}/cmake/aws-cpp-sdk-translate
%{_libdir}/cmake/aws-cpp-sdk-trustedadvisor
%{_libdir}/cmake/aws-cpp-sdk-verifiedpermissions
%{_libdir}/cmake/aws-cpp-sdk-voice-id
%{_libdir}/cmake/aws-cpp-sdk-vpc-lattice
%{_libdir}/cmake/aws-cpp-sdk-waf-regional
%{_libdir}/cmake/aws-cpp-sdk-waf
%{_libdir}/cmake/aws-cpp-sdk-wafv2
%{_libdir}/cmake/aws-cpp-sdk-wellarchitected
%{_libdir}/cmake/aws-cpp-sdk-wisdom
%{_libdir}/cmake/aws-cpp-sdk-workdocs
%{_libdir}/cmake/aws-cpp-sdk-worklink
%{_libdir}/cmake/aws-cpp-sdk-workmail
%{_libdir}/cmake/aws-cpp-sdk-workmailmessageflow
%{_libdir}/cmake/aws-cpp-sdk-workspaces-thin-client
%{_libdir}/cmake/aws-cpp-sdk-workspaces-web
%{_libdir}/cmake/aws-cpp-sdk-workspaces
%{_libdir}/cmake/aws-cpp-sdk-xray
%{_pkgconfigdir}/aws-cpp-sdk-AWSMigrationHub.pc
%{_pkgconfigdir}/aws-cpp-sdk-access-management.pc
%{_pkgconfigdir}/aws-cpp-sdk-accessanalyzer.pc
%{_pkgconfigdir}/aws-cpp-sdk-account.pc
%{_pkgconfigdir}/aws-cpp-sdk-acm-pca.pc
%{_pkgconfigdir}/aws-cpp-sdk-acm.pc
%{_pkgconfigdir}/aws-cpp-sdk-amp.pc
%{_pkgconfigdir}/aws-cpp-sdk-amplify.pc
%{_pkgconfigdir}/aws-cpp-sdk-amplifybackend.pc
%{_pkgconfigdir}/aws-cpp-sdk-amplifyuibuilder.pc
%{_pkgconfigdir}/aws-cpp-sdk-apigateway.pc
%{_pkgconfigdir}/aws-cpp-sdk-apigatewaymanagementapi.pc
%{_pkgconfigdir}/aws-cpp-sdk-apigatewayv2.pc
%{_pkgconfigdir}/aws-cpp-sdk-appconfig.pc
%{_pkgconfigdir}/aws-cpp-sdk-appconfigdata.pc
%{_pkgconfigdir}/aws-cpp-sdk-appfabric.pc
%{_pkgconfigdir}/aws-cpp-sdk-appflow.pc
%{_pkgconfigdir}/aws-cpp-sdk-appintegrations.pc
%{_pkgconfigdir}/aws-cpp-sdk-application-autoscaling.pc
%{_pkgconfigdir}/aws-cpp-sdk-application-insights.pc
%{_pkgconfigdir}/aws-cpp-sdk-application-signals.pc
%{_pkgconfigdir}/aws-cpp-sdk-applicationcostprofiler.pc
%{_pkgconfigdir}/aws-cpp-sdk-appmesh.pc
%{_pkgconfigdir}/aws-cpp-sdk-apprunner.pc
%{_pkgconfigdir}/aws-cpp-sdk-appstream.pc
%{_pkgconfigdir}/aws-cpp-sdk-appsync.pc
%{_pkgconfigdir}/aws-cpp-sdk-apptest.pc
%{_pkgconfigdir}/aws-cpp-sdk-arc-zonal-shift.pc
%{_pkgconfigdir}/aws-cpp-sdk-artifact.pc
%{_pkgconfigdir}/aws-cpp-sdk-athena.pc
%{_pkgconfigdir}/aws-cpp-sdk-auditmanager.pc
%{_pkgconfigdir}/aws-cpp-sdk-autoscaling-plans.pc
%{_pkgconfigdir}/aws-cpp-sdk-autoscaling.pc
%{_pkgconfigdir}/aws-cpp-sdk-awstransfer.pc
%{_pkgconfigdir}/aws-cpp-sdk-b2bi.pc
%{_pkgconfigdir}/aws-cpp-sdk-backup-gateway.pc
%{_pkgconfigdir}/aws-cpp-sdk-backup.pc
%{_pkgconfigdir}/aws-cpp-sdk-backupsearch.pc
%{_pkgconfigdir}/aws-cpp-sdk-batch.pc
%{_pkgconfigdir}/aws-cpp-sdk-bcm-data-exports.pc
%{_pkgconfigdir}/aws-cpp-sdk-bcm-pricing-calculator.pc
%{_pkgconfigdir}/aws-cpp-sdk-bedrock-agent-runtime.pc
%{_pkgconfigdir}/aws-cpp-sdk-bedrock-agent.pc
%{_pkgconfigdir}/aws-cpp-sdk-bedrock-data-automation-runtime.pc
%{_pkgconfigdir}/aws-cpp-sdk-bedrock-data-automation.pc
%{_pkgconfigdir}/aws-cpp-sdk-bedrock-runtime.pc
%{_pkgconfigdir}/aws-cpp-sdk-bedrock.pc
%{_pkgconfigdir}/aws-cpp-sdk-billing.pc
%{_pkgconfigdir}/aws-cpp-sdk-billingconductor.pc
%{_pkgconfigdir}/aws-cpp-sdk-braket.pc
%{_pkgconfigdir}/aws-cpp-sdk-budgets.pc
%{_pkgconfigdir}/aws-cpp-sdk-ce.pc
%{_pkgconfigdir}/aws-cpp-sdk-chatbot.pc
%{_pkgconfigdir}/aws-cpp-sdk-chime-sdk-identity.pc
%{_pkgconfigdir}/aws-cpp-sdk-chime-sdk-media-pipelines.pc
%{_pkgconfigdir}/aws-cpp-sdk-chime-sdk-meetings.pc
%{_pkgconfigdir}/aws-cpp-sdk-chime-sdk-messaging.pc
%{_pkgconfigdir}/aws-cpp-sdk-chime-sdk-voice.pc
%{_pkgconfigdir}/aws-cpp-sdk-chime.pc
%{_pkgconfigdir}/aws-cpp-sdk-cleanrooms.pc
%{_pkgconfigdir}/aws-cpp-sdk-cleanroomsml.pc
%{_pkgconfigdir}/aws-cpp-sdk-cloud9.pc
%{_pkgconfigdir}/aws-cpp-sdk-cloudcontrol.pc
%{_pkgconfigdir}/aws-cpp-sdk-clouddirectory.pc
%{_pkgconfigdir}/aws-cpp-sdk-cloudformation.pc
%{_pkgconfigdir}/aws-cpp-sdk-cloudfront-keyvaluestore.pc
%{_pkgconfigdir}/aws-cpp-sdk-cloudfront.pc
%{_pkgconfigdir}/aws-cpp-sdk-cloudhsm.pc
%{_pkgconfigdir}/aws-cpp-sdk-cloudhsmv2.pc
%{_pkgconfigdir}/aws-cpp-sdk-cloudsearch.pc
%{_pkgconfigdir}/aws-cpp-sdk-cloudsearchdomain.pc
%{_pkgconfigdir}/aws-cpp-sdk-cloudtrail-data.pc
%{_pkgconfigdir}/aws-cpp-sdk-cloudtrail.pc
%{_pkgconfigdir}/aws-cpp-sdk-codeartifact.pc
%{_pkgconfigdir}/aws-cpp-sdk-codebuild.pc
%{_pkgconfigdir}/aws-cpp-sdk-codecatalyst.pc
%{_pkgconfigdir}/aws-cpp-sdk-codecommit.pc
%{_pkgconfigdir}/aws-cpp-sdk-codeconnections.pc
%{_pkgconfigdir}/aws-cpp-sdk-codedeploy.pc
%{_pkgconfigdir}/aws-cpp-sdk-codeguru-reviewer.pc
%{_pkgconfigdir}/aws-cpp-sdk-codeguru-security.pc
%{_pkgconfigdir}/aws-cpp-sdk-codeguruprofiler.pc
%{_pkgconfigdir}/aws-cpp-sdk-codepipeline.pc
%{_pkgconfigdir}/aws-cpp-sdk-codestar-connections.pc
%{_pkgconfigdir}/aws-cpp-sdk-codestar-notifications.pc
%{_pkgconfigdir}/aws-cpp-sdk-cognito-identity.pc
%{_pkgconfigdir}/aws-cpp-sdk-cognito-idp.pc
%{_pkgconfigdir}/aws-cpp-sdk-cognito-sync.pc
%{_pkgconfigdir}/aws-cpp-sdk-comprehend.pc
%{_pkgconfigdir}/aws-cpp-sdk-comprehendmedical.pc
%{_pkgconfigdir}/aws-cpp-sdk-compute-optimizer.pc
%{_pkgconfigdir}/aws-cpp-sdk-config.pc
%{_pkgconfigdir}/aws-cpp-sdk-connect-contact-lens.pc
%{_pkgconfigdir}/aws-cpp-sdk-connect.pc
%{_pkgconfigdir}/aws-cpp-sdk-connectcampaigns.pc
%{_pkgconfigdir}/aws-cpp-sdk-connectcampaignsv2.pc
%{_pkgconfigdir}/aws-cpp-sdk-connectcases.pc
%{_pkgconfigdir}/aws-cpp-sdk-connectparticipant.pc
%{_pkgconfigdir}/aws-cpp-sdk-controlcatalog.pc
%{_pkgconfigdir}/aws-cpp-sdk-controltower.pc
%{_pkgconfigdir}/aws-cpp-sdk-core.pc
%{_pkgconfigdir}/aws-cpp-sdk-cost-optimization-hub.pc
%{_pkgconfigdir}/aws-cpp-sdk-cur.pc
%{_pkgconfigdir}/aws-cpp-sdk-customer-profiles.pc
%{_pkgconfigdir}/aws-cpp-sdk-databrew.pc
%{_pkgconfigdir}/aws-cpp-sdk-dataexchange.pc
%{_pkgconfigdir}/aws-cpp-sdk-datapipeline.pc
%{_pkgconfigdir}/aws-cpp-sdk-datasync.pc
%{_pkgconfigdir}/aws-cpp-sdk-datazone.pc
%{_pkgconfigdir}/aws-cpp-sdk-dax.pc
%{_pkgconfigdir}/aws-cpp-sdk-deadline.pc
%{_pkgconfigdir}/aws-cpp-sdk-detective.pc
%{_pkgconfigdir}/aws-cpp-sdk-devicefarm.pc
%{_pkgconfigdir}/aws-cpp-sdk-devops-guru.pc
%{_pkgconfigdir}/aws-cpp-sdk-directconnect.pc
%{_pkgconfigdir}/aws-cpp-sdk-directory-service-data.pc
%{_pkgconfigdir}/aws-cpp-sdk-discovery.pc
%{_pkgconfigdir}/aws-cpp-sdk-dlm.pc
%{_pkgconfigdir}/aws-cpp-sdk-dms.pc
%{_pkgconfigdir}/aws-cpp-sdk-docdb-elastic.pc
%{_pkgconfigdir}/aws-cpp-sdk-docdb.pc
%{_pkgconfigdir}/aws-cpp-sdk-drs.pc
%{_pkgconfigdir}/aws-cpp-sdk-ds.pc
%{_pkgconfigdir}/aws-cpp-sdk-dsql.pc
%{_pkgconfigdir}/aws-cpp-sdk-dynamodb.pc
%{_pkgconfigdir}/aws-cpp-sdk-dynamodbstreams.pc
%{_pkgconfigdir}/aws-cpp-sdk-ebs.pc
%{_pkgconfigdir}/aws-cpp-sdk-ec2-instance-connect.pc
%{_pkgconfigdir}/aws-cpp-sdk-ec2.pc
%{_pkgconfigdir}/aws-cpp-sdk-ecr-public.pc
%{_pkgconfigdir}/aws-cpp-sdk-ecr.pc
%{_pkgconfigdir}/aws-cpp-sdk-ecs.pc
%{_pkgconfigdir}/aws-cpp-sdk-eks-auth.pc
%{_pkgconfigdir}/aws-cpp-sdk-eks.pc
%{_pkgconfigdir}/aws-cpp-sdk-elasticache.pc
%{_pkgconfigdir}/aws-cpp-sdk-elasticbeanstalk.pc
%{_pkgconfigdir}/aws-cpp-sdk-elasticfilesystem.pc
%{_pkgconfigdir}/aws-cpp-sdk-elasticloadbalancing.pc
%{_pkgconfigdir}/aws-cpp-sdk-elasticloadbalancingv2.pc
%{_pkgconfigdir}/aws-cpp-sdk-elasticmapreduce.pc
%{_pkgconfigdir}/aws-cpp-sdk-elastictranscoder.pc
%{_pkgconfigdir}/aws-cpp-sdk-email.pc
%{_pkgconfigdir}/aws-cpp-sdk-emr-containers.pc
%{_pkgconfigdir}/aws-cpp-sdk-emr-serverless.pc
%{_pkgconfigdir}/aws-cpp-sdk-entityresolution.pc
%{_pkgconfigdir}/aws-cpp-sdk-es.pc
%{_pkgconfigdir}/aws-cpp-sdk-eventbridge.pc
%{_pkgconfigdir}/aws-cpp-sdk-events.pc
%{_pkgconfigdir}/aws-cpp-sdk-evidently.pc
%{_pkgconfigdir}/aws-cpp-sdk-evs.pc
%{_pkgconfigdir}/aws-cpp-sdk-finspace-data.pc
%{_pkgconfigdir}/aws-cpp-sdk-finspace.pc
%{_pkgconfigdir}/aws-cpp-sdk-firehose.pc
%{_pkgconfigdir}/aws-cpp-sdk-fis.pc
%{_pkgconfigdir}/aws-cpp-sdk-fms.pc
%{_pkgconfigdir}/aws-cpp-sdk-forecast.pc
%{_pkgconfigdir}/aws-cpp-sdk-forecastquery.pc
%{_pkgconfigdir}/aws-cpp-sdk-frauddetector.pc
%{_pkgconfigdir}/aws-cpp-sdk-freetier.pc
%{_pkgconfigdir}/aws-cpp-sdk-fsx.pc
%{_pkgconfigdir}/aws-cpp-sdk-gamelift.pc
%{_pkgconfigdir}/aws-cpp-sdk-gameliftstreams.pc
%{_pkgconfigdir}/aws-cpp-sdk-geo-maps.pc
%{_pkgconfigdir}/aws-cpp-sdk-geo-places.pc
%{_pkgconfigdir}/aws-cpp-sdk-geo-routes.pc
%{_pkgconfigdir}/aws-cpp-sdk-glacier.pc
%{_pkgconfigdir}/aws-cpp-sdk-globalaccelerator.pc
%{_pkgconfigdir}/aws-cpp-sdk-glue.pc
%{_pkgconfigdir}/aws-cpp-sdk-grafana.pc
%{_pkgconfigdir}/aws-cpp-sdk-greengrass.pc
%{_pkgconfigdir}/aws-cpp-sdk-greengrassv2.pc
%{_pkgconfigdir}/aws-cpp-sdk-groundstation.pc
%{_pkgconfigdir}/aws-cpp-sdk-guardduty.pc
%{_pkgconfigdir}/aws-cpp-sdk-health.pc
%{_pkgconfigdir}/aws-cpp-sdk-healthlake.pc
%{_pkgconfigdir}/aws-cpp-sdk-iam.pc
%{_pkgconfigdir}/aws-cpp-sdk-identity-management.pc
%{_pkgconfigdir}/aws-cpp-sdk-identitystore.pc
%{_pkgconfigdir}/aws-cpp-sdk-imagebuilder.pc
%{_pkgconfigdir}/aws-cpp-sdk-importexport.pc
%{_pkgconfigdir}/aws-cpp-sdk-inspector-scan.pc
%{_pkgconfigdir}/aws-cpp-sdk-inspector.pc
%{_pkgconfigdir}/aws-cpp-sdk-inspector2.pc
%{_pkgconfigdir}/aws-cpp-sdk-internetmonitor.pc
%{_pkgconfigdir}/aws-cpp-sdk-invoicing.pc
%{_pkgconfigdir}/aws-cpp-sdk-iot-data.pc
%{_pkgconfigdir}/aws-cpp-sdk-iot-jobs-data.pc
%{_pkgconfigdir}/aws-cpp-sdk-iot-managed-integrations.pc
%{_pkgconfigdir}/aws-cpp-sdk-iot.pc
%{_pkgconfigdir}/aws-cpp-sdk-iot1click-devices.pc
%{_pkgconfigdir}/aws-cpp-sdk-iot1click-projects.pc
%{_pkgconfigdir}/aws-cpp-sdk-iotanalytics.pc
%{_pkgconfigdir}/aws-cpp-sdk-iotdeviceadvisor.pc
%{_pkgconfigdir}/aws-cpp-sdk-iotevents-data.pc
%{_pkgconfigdir}/aws-cpp-sdk-iotevents.pc
%{_pkgconfigdir}/aws-cpp-sdk-iotfleethub.pc
%{_pkgconfigdir}/aws-cpp-sdk-iotfleetwise.pc
%{_pkgconfigdir}/aws-cpp-sdk-iotsecuretunneling.pc
%{_pkgconfigdir}/aws-cpp-sdk-iotsitewise.pc
%{_pkgconfigdir}/aws-cpp-sdk-iotthingsgraph.pc
%{_pkgconfigdir}/aws-cpp-sdk-iottwinmaker.pc
%{_pkgconfigdir}/aws-cpp-sdk-iotwireless.pc
%{_pkgconfigdir}/aws-cpp-sdk-ivs-realtime.pc
%{_pkgconfigdir}/aws-cpp-sdk-ivs.pc
%{_pkgconfigdir}/aws-cpp-sdk-ivschat.pc
%{_pkgconfigdir}/aws-cpp-sdk-kafka.pc
%{_pkgconfigdir}/aws-cpp-sdk-kafkaconnect.pc
%{_pkgconfigdir}/aws-cpp-sdk-kendra-ranking.pc
%{_pkgconfigdir}/aws-cpp-sdk-kendra.pc
%{_pkgconfigdir}/aws-cpp-sdk-keyspaces.pc
%{_pkgconfigdir}/aws-cpp-sdk-kinesis-video-archived-media.pc
%{_pkgconfigdir}/aws-cpp-sdk-kinesis-video-media.pc
%{_pkgconfigdir}/aws-cpp-sdk-kinesis-video-signaling.pc
%{_pkgconfigdir}/aws-cpp-sdk-kinesis-video-webrtc-storage.pc
%{_pkgconfigdir}/aws-cpp-sdk-kinesis.pc
%{_pkgconfigdir}/aws-cpp-sdk-kinesisanalytics.pc
%{_pkgconfigdir}/aws-cpp-sdk-kinesisanalyticsv2.pc
%{_pkgconfigdir}/aws-cpp-sdk-kinesisvideo.pc
%{_pkgconfigdir}/aws-cpp-sdk-kms.pc
%{_pkgconfigdir}/aws-cpp-sdk-lakeformation.pc
%{_pkgconfigdir}/aws-cpp-sdk-lambda.pc
%{_pkgconfigdir}/aws-cpp-sdk-launch-wizard.pc
%{_pkgconfigdir}/aws-cpp-sdk-lex-models.pc
%{_pkgconfigdir}/aws-cpp-sdk-lex.pc
%{_pkgconfigdir}/aws-cpp-sdk-lexv2-models.pc
%{_pkgconfigdir}/aws-cpp-sdk-lexv2-runtime.pc
%{_pkgconfigdir}/aws-cpp-sdk-license-manager-linux-subscriptions.pc
%{_pkgconfigdir}/aws-cpp-sdk-license-manager-user-subscriptions.pc
%{_pkgconfigdir}/aws-cpp-sdk-license-manager.pc
%{_pkgconfigdir}/aws-cpp-sdk-lightsail.pc
%{_pkgconfigdir}/aws-cpp-sdk-location.pc
%{_pkgconfigdir}/aws-cpp-sdk-logs.pc
%{_pkgconfigdir}/aws-cpp-sdk-lookoutequipment.pc
%{_pkgconfigdir}/aws-cpp-sdk-lookoutmetrics.pc
%{_pkgconfigdir}/aws-cpp-sdk-lookoutvision.pc
%{_pkgconfigdir}/aws-cpp-sdk-m2.pc
%{_pkgconfigdir}/aws-cpp-sdk-machinelearning.pc
%{_pkgconfigdir}/aws-cpp-sdk-macie2.pc
%{_pkgconfigdir}/aws-cpp-sdk-mailmanager.pc
%{_pkgconfigdir}/aws-cpp-sdk-managedblockchain-query.pc
%{_pkgconfigdir}/aws-cpp-sdk-managedblockchain.pc
%{_pkgconfigdir}/aws-cpp-sdk-marketplace-agreement.pc
%{_pkgconfigdir}/aws-cpp-sdk-marketplace-catalog.pc
%{_pkgconfigdir}/aws-cpp-sdk-marketplace-deployment.pc
%{_pkgconfigdir}/aws-cpp-sdk-marketplace-entitlement.pc
%{_pkgconfigdir}/aws-cpp-sdk-marketplace-reporting.pc
%{_pkgconfigdir}/aws-cpp-sdk-marketplacecommerceanalytics.pc
%{_pkgconfigdir}/aws-cpp-sdk-mediaconnect.pc
%{_pkgconfigdir}/aws-cpp-sdk-mediaconvert.pc
%{_pkgconfigdir}/aws-cpp-sdk-medialive.pc
%{_pkgconfigdir}/aws-cpp-sdk-mediapackage-vod.pc
%{_pkgconfigdir}/aws-cpp-sdk-mediapackage.pc
%{_pkgconfigdir}/aws-cpp-sdk-mediapackagev2.pc
%{_pkgconfigdir}/aws-cpp-sdk-mediastore-data.pc
%{_pkgconfigdir}/aws-cpp-sdk-mediastore.pc
%{_pkgconfigdir}/aws-cpp-sdk-mediatailor.pc
%{_pkgconfigdir}/aws-cpp-sdk-medical-imaging.pc
%{_pkgconfigdir}/aws-cpp-sdk-memorydb.pc
%{_pkgconfigdir}/aws-cpp-sdk-meteringmarketplace.pc
%{_pkgconfigdir}/aws-cpp-sdk-mgn.pc
%{_pkgconfigdir}/aws-cpp-sdk-migration-hub-refactor-spaces.pc
%{_pkgconfigdir}/aws-cpp-sdk-migrationhub-config.pc
%{_pkgconfigdir}/aws-cpp-sdk-migrationhuborchestrator.pc
%{_pkgconfigdir}/aws-cpp-sdk-migrationhubstrategy.pc
%{_pkgconfigdir}/aws-cpp-sdk-monitoring.pc
%{_pkgconfigdir}/aws-cpp-sdk-mq.pc
%{_pkgconfigdir}/aws-cpp-sdk-mturk-requester.pc
%{_pkgconfigdir}/aws-cpp-sdk-mwaa.pc
%{_pkgconfigdir}/aws-cpp-sdk-neptune-graph.pc
%{_pkgconfigdir}/aws-cpp-sdk-neptune.pc
%{_pkgconfigdir}/aws-cpp-sdk-neptunedata.pc
%{_pkgconfigdir}/aws-cpp-sdk-network-firewall.pc
%{_pkgconfigdir}/aws-cpp-sdk-networkflowmonitor.pc
%{_pkgconfigdir}/aws-cpp-sdk-networkmanager.pc
%{_pkgconfigdir}/aws-cpp-sdk-networkmonitor.pc
%{_pkgconfigdir}/aws-cpp-sdk-notifications.pc
%{_pkgconfigdir}/aws-cpp-sdk-notificationscontacts.pc
%{_pkgconfigdir}/aws-cpp-sdk-oam.pc
%{_pkgconfigdir}/aws-cpp-sdk-observabilityadmin.pc
%{_pkgconfigdir}/aws-cpp-sdk-omics.pc
%{_pkgconfigdir}/aws-cpp-sdk-opensearch.pc
%{_pkgconfigdir}/aws-cpp-sdk-opensearchserverless.pc
%{_pkgconfigdir}/aws-cpp-sdk-opsworks.pc
%{_pkgconfigdir}/aws-cpp-sdk-opsworkscm.pc
%{_pkgconfigdir}/aws-cpp-sdk-organizations.pc
%{_pkgconfigdir}/aws-cpp-sdk-osis.pc
%{_pkgconfigdir}/aws-cpp-sdk-outposts.pc
%{_pkgconfigdir}/aws-cpp-sdk-panorama.pc
%{_pkgconfigdir}/aws-cpp-sdk-partnercentral-selling.pc
%{_pkgconfigdir}/aws-cpp-sdk-payment-cryptography-data.pc
%{_pkgconfigdir}/aws-cpp-sdk-payment-cryptography.pc
%{_pkgconfigdir}/aws-cpp-sdk-pca-connector-ad.pc
%{_pkgconfigdir}/aws-cpp-sdk-pca-connector-scep.pc
%{_pkgconfigdir}/aws-cpp-sdk-pcs.pc
%{_pkgconfigdir}/aws-cpp-sdk-personalize-events.pc
%{_pkgconfigdir}/aws-cpp-sdk-personalize-runtime.pc
%{_pkgconfigdir}/aws-cpp-sdk-personalize.pc
%{_pkgconfigdir}/aws-cpp-sdk-pi.pc
%{_pkgconfigdir}/aws-cpp-sdk-pinpoint-email.pc
%{_pkgconfigdir}/aws-cpp-sdk-pinpoint-sms-voice-v2.pc
%{_pkgconfigdir}/aws-cpp-sdk-pinpoint.pc
%{_pkgconfigdir}/aws-cpp-sdk-pipes.pc
%{_pkgconfigdir}/aws-cpp-sdk-polly.pc
%{_pkgconfigdir}/aws-cpp-sdk-pricing.pc
%{_pkgconfigdir}/aws-cpp-sdk-proton.pc
%{_pkgconfigdir}/aws-cpp-sdk-qapps.pc
%{_pkgconfigdir}/aws-cpp-sdk-qbusiness.pc
%{_pkgconfigdir}/aws-cpp-sdk-qconnect.pc
%{_pkgconfigdir}/aws-cpp-sdk-qldb-session.pc
%{_pkgconfigdir}/aws-cpp-sdk-qldb.pc
%{_pkgconfigdir}/aws-cpp-sdk-queues.pc
%{_pkgconfigdir}/aws-cpp-sdk-quicksight.pc
%{_pkgconfigdir}/aws-cpp-sdk-ram.pc
%{_pkgconfigdir}/aws-cpp-sdk-rbin.pc
%{_pkgconfigdir}/aws-cpp-sdk-rds-data.pc
%{_pkgconfigdir}/aws-cpp-sdk-rds.pc
%{_pkgconfigdir}/aws-cpp-sdk-redshift-data.pc
%{_pkgconfigdir}/aws-cpp-sdk-redshift-serverless.pc
%{_pkgconfigdir}/aws-cpp-sdk-redshift.pc
%{_pkgconfigdir}/aws-cpp-sdk-rekognition.pc
%{_pkgconfigdir}/aws-cpp-sdk-repostspace.pc
%{_pkgconfigdir}/aws-cpp-sdk-resiliencehub.pc
%{_pkgconfigdir}/aws-cpp-sdk-resource-explorer-2.pc
%{_pkgconfigdir}/aws-cpp-sdk-resource-groups.pc
%{_pkgconfigdir}/aws-cpp-sdk-resourcegroupstaggingapi.pc
%{_pkgconfigdir}/aws-cpp-sdk-robomaker.pc
%{_pkgconfigdir}/aws-cpp-sdk-rolesanywhere.pc
%{_pkgconfigdir}/aws-cpp-sdk-route53-recovery-cluster.pc
%{_pkgconfigdir}/aws-cpp-sdk-route53-recovery-control-config.pc
%{_pkgconfigdir}/aws-cpp-sdk-route53-recovery-readiness.pc
%{_pkgconfigdir}/aws-cpp-sdk-route53.pc
%{_pkgconfigdir}/aws-cpp-sdk-route53domains.pc
%{_pkgconfigdir}/aws-cpp-sdk-route53profiles.pc
%{_pkgconfigdir}/aws-cpp-sdk-route53resolver.pc
%{_pkgconfigdir}/aws-cpp-sdk-rum.pc
%{_pkgconfigdir}/aws-cpp-sdk-s3-crt.pc
%{_pkgconfigdir}/aws-cpp-sdk-s3-encryption.pc
%{_pkgconfigdir}/aws-cpp-sdk-s3.pc
%{_pkgconfigdir}/aws-cpp-sdk-s3control.pc
%{_pkgconfigdir}/aws-cpp-sdk-s3outposts.pc
%{_pkgconfigdir}/aws-cpp-sdk-s3tables.pc
%{_pkgconfigdir}/aws-cpp-sdk-sagemaker-a2i-runtime.pc
%{_pkgconfigdir}/aws-cpp-sdk-sagemaker-edge.pc
%{_pkgconfigdir}/aws-cpp-sdk-sagemaker-featurestore-runtime.pc
%{_pkgconfigdir}/aws-cpp-sdk-sagemaker-geospatial.pc
%{_pkgconfigdir}/aws-cpp-sdk-sagemaker-metrics.pc
%{_pkgconfigdir}/aws-cpp-sdk-sagemaker-runtime.pc
%{_pkgconfigdir}/aws-cpp-sdk-sagemaker.pc
%{_pkgconfigdir}/aws-cpp-sdk-savingsplans.pc
%{_pkgconfigdir}/aws-cpp-sdk-scheduler.pc
%{_pkgconfigdir}/aws-cpp-sdk-schemas.pc
%{_pkgconfigdir}/aws-cpp-sdk-sdb.pc
%{_pkgconfigdir}/aws-cpp-sdk-secretsmanager.pc
%{_pkgconfigdir}/aws-cpp-sdk-security-ir.pc
%{_pkgconfigdir}/aws-cpp-sdk-securityhub.pc
%{_pkgconfigdir}/aws-cpp-sdk-securitylake.pc
%{_pkgconfigdir}/aws-cpp-sdk-serverlessrepo.pc
%{_pkgconfigdir}/aws-cpp-sdk-service-quotas.pc
%{_pkgconfigdir}/aws-cpp-sdk-servicecatalog-appregistry.pc
%{_pkgconfigdir}/aws-cpp-sdk-servicecatalog.pc
%{_pkgconfigdir}/aws-cpp-sdk-servicediscovery.pc
%{_pkgconfigdir}/aws-cpp-sdk-sesv2.pc
%{_pkgconfigdir}/aws-cpp-sdk-shield.pc
%{_pkgconfigdir}/aws-cpp-sdk-signer.pc
%{_pkgconfigdir}/aws-cpp-sdk-simspaceweaver.pc
%{_pkgconfigdir}/aws-cpp-sdk-sms-voice.pc
%{_pkgconfigdir}/aws-cpp-sdk-sms.pc
%{_pkgconfigdir}/aws-cpp-sdk-snow-device-management.pc
%{_pkgconfigdir}/aws-cpp-sdk-snowball.pc
%{_pkgconfigdir}/aws-cpp-sdk-sns.pc
%{_pkgconfigdir}/aws-cpp-sdk-socialmessaging.pc
%{_pkgconfigdir}/aws-cpp-sdk-sqs.pc
%{_pkgconfigdir}/aws-cpp-sdk-ssm-contacts.pc
%{_pkgconfigdir}/aws-cpp-sdk-ssm-guiconnect.pc
%{_pkgconfigdir}/aws-cpp-sdk-ssm-incidents.pc
%{_pkgconfigdir}/aws-cpp-sdk-ssm-quicksetup.pc
%{_pkgconfigdir}/aws-cpp-sdk-ssm-sap.pc
%{_pkgconfigdir}/aws-cpp-sdk-ssm.pc
%{_pkgconfigdir}/aws-cpp-sdk-sso-admin.pc
%{_pkgconfigdir}/aws-cpp-sdk-sso-oidc.pc
%{_pkgconfigdir}/aws-cpp-sdk-sso.pc
%{_pkgconfigdir}/aws-cpp-sdk-states.pc
%{_pkgconfigdir}/aws-cpp-sdk-storagegateway.pc
%{_pkgconfigdir}/aws-cpp-sdk-sts.pc
%{_pkgconfigdir}/aws-cpp-sdk-supplychain.pc
%{_pkgconfigdir}/aws-cpp-sdk-support-app.pc
%{_pkgconfigdir}/aws-cpp-sdk-support.pc
%{_pkgconfigdir}/aws-cpp-sdk-swf.pc
%{_pkgconfigdir}/aws-cpp-sdk-synthetics.pc
%{_pkgconfigdir}/aws-cpp-sdk-taxsettings.pc
%{_pkgconfigdir}/aws-cpp-sdk-text-to-speech.pc
%{_pkgconfigdir}/aws-cpp-sdk-textract.pc
%{_pkgconfigdir}/aws-cpp-sdk-timestream-influxdb.pc
%{_pkgconfigdir}/aws-cpp-sdk-timestream-query.pc
%{_pkgconfigdir}/aws-cpp-sdk-timestream-write.pc
%{_pkgconfigdir}/aws-cpp-sdk-tnb.pc
%{_pkgconfigdir}/aws-cpp-sdk-transcribe.pc
%{_pkgconfigdir}/aws-cpp-sdk-transcribestreaming.pc
%{_pkgconfigdir}/aws-cpp-sdk-transfer.pc
%{_pkgconfigdir}/aws-cpp-sdk-translate.pc
%{_pkgconfigdir}/aws-cpp-sdk-trustedadvisor.pc
%{_pkgconfigdir}/aws-cpp-sdk-verifiedpermissions.pc
%{_pkgconfigdir}/aws-cpp-sdk-voice-id.pc
%{_pkgconfigdir}/aws-cpp-sdk-vpc-lattice.pc
%{_pkgconfigdir}/aws-cpp-sdk-waf-regional.pc
%{_pkgconfigdir}/aws-cpp-sdk-waf.pc
%{_pkgconfigdir}/aws-cpp-sdk-wafv2.pc
%{_pkgconfigdir}/aws-cpp-sdk-wellarchitected.pc
%{_pkgconfigdir}/aws-cpp-sdk-wisdom.pc
%{_pkgconfigdir}/aws-cpp-sdk-workdocs.pc
%{_pkgconfigdir}/aws-cpp-sdk-worklink.pc
%{_pkgconfigdir}/aws-cpp-sdk-workmail.pc
%{_pkgconfigdir}/aws-cpp-sdk-workmailmessageflow.pc
%{_pkgconfigdir}/aws-cpp-sdk-workspaces-thin-client.pc
%{_pkgconfigdir}/aws-cpp-sdk-workspaces-web.pc
%{_pkgconfigdir}/aws-cpp-sdk-workspaces.pc
%{_pkgconfigdir}/aws-cpp-sdk-xray.pc
