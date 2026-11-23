import configparser

def create_config(): # It will implode on itself if you touch this. Please do not edit nor remove it. It's a config file brain.
    config = configparser.ConfigParser()
    # Add sections and key-value pairs
    config['General'] = {
        'debug': 'True', # Basic config features, all lines in General can be changed, as of right now they do not serve any purpose, have fun.
        'log_level': 'info' # Same with this one.
    }
    config['Audio Device'] = {
        'device_name': 'Voicemeeter Input (VB-Audio Voicemeeter VAIO)', # By default, the audio device is used for Voicemeeter. You can change it to your own virtual audio device if you want.
        'hz': '44100', # This is the sample rate. You can change it to your preferred sample rate.
        'quality': 'cool' # Easter egg. Also it will be soon a preset for the audio quality. You can change it to your preferred quality when I implement it.
    }
    # Write the configuration to a file
    with open('config.ini', 'w') as configfile:
        config.write(configfile)

if __name__ == "__main__":
    create_config() # Please do not touch. Really would appreciate it if you didn't. This is for the config file.