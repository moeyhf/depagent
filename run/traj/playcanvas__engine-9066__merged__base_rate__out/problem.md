glTF occlusion strength not supported
This is the relevant text from the specification:

> occlusion : The occlusion texture; it indicates areas that receive less indirect lighting from ambient sources. Direct lighting is not affected. The red channel of the texture encodes the occlusion value, where 0.0 means fully-occluded area (no indirect lighting) and 1.0 means not occluded area (full indirect lighting). Other texture channels (if present) do not affect occlusion.
> 
> The texture binding for occlusion maps MAY optionally contain a scalar strength value that is used to reduce the occlusion effect. When present, it affects the occlusion value as 1.0 + strength * (occlusionTexture - 1.0).

It seems Playcanvas ignores the strength constant when rendering the resource.

Here I attach an image of a resource with a 0.5 strength being visualized in the major web engines.

<img width="2204" height="981" alt="Image" src="https://github.com/user-attachments/assets/debeb7d2-2ac6-40b6-a422-02c392c7b8a3" />
