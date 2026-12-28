# Makes PhoneSamples.xcodeproj from the app target's own file list. ONBOARDING=1 makes Onboarding.xcodeproj
# instead: the app's current onboarding and nothing generated, so it keeps up with the app.
require "xcodeproj"
here = __dir__
app = Xcodeproj::Project.open(File.join(here, "../../Bhagavad-Gita-Verses-iOS-App/Bhagavad Gita Verses.xcodeproj"))
from = app.targets.find { |t| t.name == "Bhagavad Gita Verses" }
onboarding = ENV["ONBOARDING"]
project = Xcodeproj::Project.new(File.join(here, onboarding ? "Onboarding.xcodeproj" : "PhoneSamples.xcodeproj"))
target = project.new_target(:application, "PhoneSamples", :ios, "18.0")
mine = Dir[File.join(here, onboarding ? "Onboarding/*" : "{Generated,Sources}/*")]
replaced = mine.map { |p| File.basename(p) } + ["BhagavadGitaApp.swift"]
ml = /mlpackage$|Tokenizer\/|lessons_f32/
paths = ->(phase) { phase.files.map { |f| f.file_ref&.real_path&.to_s }.compact.reject { |p| replaced.include?(File.basename(p)) || p =~ ml } }
(paths.(from.source_build_phase) + mine.grep(/swift$/)).each { |p| target.add_file_references([project.main_group.new_file(p)]) }
(paths.(from.resources_build_phase) + mine.grep(/json$/)).each { |p| target.add_resources([project.main_group.new_file(p)]) }
app.root_object.package_references.each do |r|
  next unless from.package_product_dependencies.any? { |d| d.package == r }
  ref = project.new(Xcodeproj::Project::Object::XCRemoteSwiftPackageReference)
  ref.repositoryURL = r.repositoryURL; ref.requirement = r.requirement
  project.root_object.package_references << ref
  from.package_product_dependencies.select { |d| d.package == r }.each do |d|
    dep = project.new(Xcodeproj::Project::Object::XCSwiftPackageProductDependency)
    dep.package = ref; dep.product_name = d.product_name
    target.package_product_dependencies << dep
    file = project.new(Xcodeproj::Project::Object::PBXBuildFile); file.product_ref = dep
    target.frameworks_build_phase.files << file
  end
end
target.build_configurations.each do |c|
  s = from.build_configurations.find { |x| x.name == c.name }.build_settings
  %w[ASSETCATALOG_COMPILER_APPICON_NAME ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME CODE_SIGN_STYLE DEVELOPMENT_TEAM SWIFT_VERSION
     GENERATE_INFOPLIST_FILE TARGETED_DEVICE_FAMILY INFOPLIST_KEY_UIApplicationSceneManifest_Generation INFOPLIST_KEY_UISupportedInterfaceOrientations].each { |k| c.build_settings[k] = s[k] }
  c.build_settings.merge!("INFOPLIST_FILE" => "Info.plist", "SAMPLE_KIND" => "sheet", "PRODUCT_BUNDLE_IDENTIFIER" => "Sne.SattvicSample.sheet",
                          "CURRENT_PROJECT_VERSION" => "1", "MARKETING_VERSION" => "1.0")
end
project.save
