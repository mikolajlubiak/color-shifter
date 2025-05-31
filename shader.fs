#version 330

// Input vertex attributes (from vertex shader)
in vec2 fragTexCoord;
in vec4 fragColor;

// Input uniform values
uniform sampler2D texture0;
uniform vec3 transform;
uniform vec3 modifier;

// Output fragment color
out vec4 finalColor;

void main()
{
    // Texel color fetching from texture sampler
    vec4 texelColor = texture(texture0, fragTexCoord)*colDiffuse*fragColor;

    vec4 color = texelColor;
    color.r = textelColor[transform.r] * modifier.r;
    color.g = textelColor[transform.g] * modifier.g;
    color.b = textelColor[transform.b] * modifier.b;

    // Calculate final fragment color
    finalColor = color;
}