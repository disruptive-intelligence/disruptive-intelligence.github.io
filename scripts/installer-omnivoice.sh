#!/usr/bin/env bash
set -euo pipefail
mkdir -p .cache/omni
cd .cache/omni
fetch() {
  curl -fsSL --retry 3 --max-time 180 "$1" -o "$2"
  echo "$3  $2" | sha256sum -c -
}
fetch https://github.com/debpalash/VoiceStudio/releases/download/v0.6.1/VoiceStudio-0.6.1-linux-x64.deb vs.deb 974c3fce02f4e30e6b7490d2399ed65045cd57d176a7f959eec96f206a2abbca
dpkg-deb --fsys-tarfile vs.deb | tar -xf - --wildcards '*/resources/bin/*'
base=https://huggingface.co/Serveurperso/OmniVoice-GGUF/resolve/361609388ae572a820d085185bbbe2a2aac4b30e
fetch "$base/omnivoice-base-Q8_0.gguf" omnivoice-base-Q8_0.gguf 2882d887921798aea13d45236556bdf8012842ab6f8cd2690943eead6289f298
fetch "$base/omnivoice-tokenizer-Q8_0.gguf" omnivoice-tokenizer-Q8_0.gguf 75204fa566a8e30984e7a1066da6557184c9fd099c8f1bc0cb5b9415edfec255
